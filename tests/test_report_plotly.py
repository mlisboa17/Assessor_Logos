import sys
import subprocess
from pathlib import Path
import json
from datetime import datetime, UTC


def run_cli(args, input_text=None):
    return subprocess.run([sys.executable, '-m', 'app'] + args, check=True, capture_output=True, text=True, input=input_text)


def test_cli_report_plotly(tmp_path):
    db = tmp_path / "finance.json"
    now = datetime.now(UTC).isoformat()
    data = [
        {"id":1, "timestamp": now, "type":"income", "category":"salary", "description":"sal", "amount":"1000"},
        {"id":2, "timestamp": now, "type":"expense", "category":"food", "description":"almoço", "amount":"20"},
    ]
    db.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    out = tmp_path / "report_plotly.html"
    proc = run_cli(["finance", "report", "--period", "weekly", "--db", str(db), "--format", "html", "--interactive", "--out", str(out)])
    assert "Relatório HTML interativo gerado em" in proc.stdout
    assert out.exists()
    text = out.read_text(encoding='utf-8')
    assert "Plotly" in text or "plotly" in text
