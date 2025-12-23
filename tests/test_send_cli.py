import os
import sys
import subprocess
import json
from pathlib import Path
from datetime import datetime, UTC


def run_cli(args, input_text=None):
    return subprocess.run([sys.executable, '-m', 'app'] + args, check=True, capture_output=True, text=True, input=input_text)


def test_cli_send_uses_env_vars(tmp_path, monkeypatch):
    db = tmp_path / "finance.json"
    now = datetime.now(UTC).isoformat()
    data = [
        {"id":1, "timestamp": now, "type":"income", "category":"salary", "description":"sal", "amount":"1000"},
    ]
    db.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    out = tmp_path / "report_send.html"
    # set env vars
    monkeypatch.setenv('TELEGRAM_BOT_TOKEN', 'token123')
    monkeypatch.setenv('TELEGRAM_CHAT_ID', '12345')

    # monkeypatch send_telegram_file to capture call
    import importlib.util
    import pathlib
    spec = importlib.util.spec_from_file_location(
        "app", pathlib.Path(__file__).resolve().parents[1] / "app.py"
    )
    app = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(app)

    calls = {}

    def fake_send_file(token, chat, path):
        calls['token'] = token
        calls['chat'] = chat
        calls['path'] = str(path)

    monkeypatch.setattr(app, 'send_telegram_file', fake_send_file)

    # call the CLI handler directly (so our monkeypatched send is used)
    app.cli_finance_send(["--db", str(db), "--format", "html", "--out", str(out)])
    assert out.exists()
    assert calls['token'] == 'token123'
    assert calls['chat'] == '12345'


def test_cli_send_with_flags(tmp_path, monkeypatch):
    db = tmp_path / "finance.json"
    now = datetime.now(UTC).isoformat()
    data = [
        {"id":1, "timestamp": now, "type":"income", "category":"salary", "description":"sal", "amount":"1000"},
    ]
    db.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    out = tmp_path / "report_send2.html"

    import importlib.util
    import pathlib
    spec = importlib.util.spec_from_file_location(
        "app", pathlib.Path(__file__).resolve().parents[1] / "app.py"
    )
    app = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(app)

    calls = {}

    def fake_send_file(token, chat, path):
        calls['token'] = token
        calls['chat'] = chat
        calls['path'] = str(path)

    monkeypatch.setattr(app, 'send_telegram_file', fake_send_file)

    # call the CLI handler directly (so our monkeypatched send is used)
    app.cli_finance_send(["--db", str(db), "--format", "html", "--interactive", "--out", str(out), "--token", "tok---", "--chat", "999"]) 
    assert out.exists()
    assert calls['token'] == 'tok---'
    assert calls['chat'] == '999'
