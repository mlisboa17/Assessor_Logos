import sys
import subprocess
import json
from pathlib import Path


def run_cli(args, input_text=None):
    return subprocess.run([sys.executable, '-m', 'app'] + args, check=True, capture_output=True, text=True, input=input_text)


def test_cli_add_yes(tmp_path):
    db = tmp_path / "finance.json"
    proc = run_cli(["finance", "add", "almoço 10 reais", "--yes", "--db", str(db)])
    assert "Salvo." in proc.stdout
    data = json.loads(db.read_text(encoding="utf-8"))
    assert len(data) == 1
    rec = data[0]
    assert rec["type"] == "expense"
    assert rec["category"] == "food"
    assert rec["amount"] == "10"


def test_cli_add_interactive_confirm(tmp_path):
    db = tmp_path / "finance2.json"
    proc = run_cli(["finance", "add", "salario 10.000,00", "--db", str(db)], input_text="y\n")
    assert "Salvo." in proc.stdout
    data = json.loads(db.read_text(encoding="utf-8"))
    assert len(data) == 1
    rec = data[0]
    assert rec["type"] == "income"
    assert rec["category"] == "salary"
    assert rec["amount"] == "10000.00"


def test_cli_add_interactive_cancel(tmp_path):
    db = tmp_path / "finance3.json"
    # send 'n' to cancel
    proc = subprocess.run([sys.executable, '-m', 'app', 'finance', 'add', 'almoço 5', '--db', str(db)], input='n\n', capture_output=True, text=True)
    assert "Cancelado." in proc.stdout
    assert not db.exists()


def test_cli_add_gastei_and_recebi(tmp_path):
    db = tmp_path / "finance4.json"
    proc1 = run_cli(["finance", "add", "gastei 20", "--yes", "--db", str(db)])
    assert "Salvo." in proc1.stdout
    proc2 = run_cli(["finance", "add", "recebi 2.500,00", "--yes", "--db", str(db)])
    assert "Salvo." in proc2.stdout
    data = json.loads(db.read_text(encoding="utf-8"))
    assert len(data) == 2
    assert data[0]["type"] == "expense"
    assert data[1]["type"] == "income"
