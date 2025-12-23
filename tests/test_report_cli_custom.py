import sys
import subprocess
import json
from pathlib import Path
from datetime import datetime, timedelta, UTC


def run_cli(args, input_text=None):
    return subprocess.run([sys.executable, '-m', 'app'] + args, check=True, capture_output=True, text=True, input=input_text)


def test_cli_report_custom_dates(tmp_path):
    db = tmp_path / "finance.json"
    now = datetime.now(UTC)
    data = [
        {"id":1, "timestamp": (now - timedelta(days=2)).isoformat(), "type":"income", "category":"salary", "description":"sal", "amount":"1000"},
        {"id":2, "timestamp": (now - timedelta(days=9)).isoformat(), "type":"expense", "category":"food", "description":"almoço", "amount":"20"},
    ]
    db.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    start = (now - timedelta(days=3)).date().isoformat()
    end = now.date().isoformat()
    proc = run_cli(["finance", "report", "--start", start, "--end", end, "--db", str(db), "--format", "json"])
    j = json.loads(proc.stdout)
    assert j["income"] == "1000"
    assert j["expenses"] == "0"

