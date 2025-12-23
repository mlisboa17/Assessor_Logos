import json
from decimal import Decimal
import pytest
import importlib.util
import pathlib
from datetime import datetime, timedelta, UTC

spec = importlib.util.spec_from_file_location(
    "app", pathlib.Path(__file__).resolve().parents[1] / "app.py"
)
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

calculate = app.calculate_weekly_report


def make_rec(amount, typ="expense", category="other", days_ago=0):
    return {
        "id": int(datetime.now(UTC).timestamp() * 1000),
        "timestamp": (datetime.now(UTC) - timedelta(days=days_ago)).isoformat(),
        "type": typ,
        "category": category,
        "description": "test",
        "amount": str(amount),
    }


def test_weekly_aggregation():
    recs = [
        make_rec("10", "expense", "food", days_ago=0),
        make_rec("20", "expense", "other", days_ago=1),
        make_rec("1000", "income", "salary", days_ago=2),
        make_rec("5", "expense", "food", days_ago=8),  # outside window
    ]
    report = calculate(recs, ref=datetime.now(UTC))
    assert report["income"] == Decimal("1000")
    assert report["expenses"] == Decimal("30")
    assert report["balance"] == Decimal("970")
    assert report["by_category"]["food"] == 10 + 0  # only 10 within window


def test_empty_db_returns_zero():
    report = calculate([], ref=datetime.now(UTC))
    assert report["income"] == Decimal("0")
    assert report["expenses"] == Decimal("0")
    assert report["balance"] == Decimal("0")


def test_custom_date_range():
    now = datetime.now(UTC)
    r1 = {
        "id": 1,
        "timestamp": (now - timedelta(days=0)).isoformat(),
        "type": "expense",
        "category": "food",
        "description": "test",
        "amount": "10",
    }
    r2 = {
        "id": 2,
        "timestamp": (now - timedelta(days=3)).isoformat(),
        "type": "expense",
        "category": "food",
        "description": "test",
        "amount": "20",
    }
    r3 = {
        "id": 3,
        "timestamp": (now - timedelta(days=10)).isoformat(),
        "type": "expense",
        "category": "food",
        "description": "test",
        "amount": "30",
    }
    start_dt = (now - timedelta(days=5)).replace(hour=0, minute=0, second=0, microsecond=0)
    end_dt = now
    report = app.calculate_report_range([r1, r2, r3], start_dt, end_dt)
    assert report["expenses"] == Decimal("30")
    assert report["count"] == 2
