import sys
import subprocess
import json
from pathlib import Path
from datetime import datetime, UTC


def run_cli(args, input_text=None):
    return subprocess.run([sys.executable, '-m', 'app'] + args, check=True, capture_output=True, text=True, input=input_text)


def test_cli_report_text(tmp_path):
    db = tmp_path / "finance.json"
    now = datetime.now(UTC).isoformat()
    data = [
        {"id":1, "timestamp": now, "type":"income", "category":"salary", "description":"sal", "amount":"1000"},
        {"id":2, "timestamp": now, "type":"expense", "category":"food", "description":"almoço", "amount":"20"},
    ]
    db.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    proc = run_cli(["finance", "report", "--period", "weekly", "--db", str(db), "--format", "text"])
    assert "Total receitas" in proc.stdout
    assert "Total despesas" in proc.stdout


def test_cli_report_json_and_csv(tmp_path):
    db = tmp_path / "finance2.json"
    now = datetime.now(UTC).isoformat()
    data = [
        {"id":1, "timestamp": now, "type":"income", "category":"salary", "description":"sal", "amount":"1000"},
        {"id":2, "timestamp": now, "type":"expense", "category":"food", "description":"almoço", "amount":"20"},
    ]
    db.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    procj = run_cli(["finance", "report", "--period", "weekly", "--db", str(db), "--format", "json"])
    j = json.loads(procj.stdout)
    assert j["income"] == "1000"
    procc = run_cli(["finance", "report", "--period", "weekly", "--db", str(db), "--format", "csv"])
    assert "category" in procc.stdout
