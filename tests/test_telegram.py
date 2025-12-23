import json
from pathlib import Path
import importlib.util
import pathlib
from datetime import datetime

spec = importlib.util.spec_from_file_location(
    "app", pathlib.Path(__file__).resolve().parents[1] / "app.py"
)
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)


def test_send_telegram_message(monkeypatch, tmp_path):
    calls = {}

    def fake_post(url, json=None, timeout=None, **kwargs):
        calls['url'] = url
        calls['json'] = json
        class R:
            def raise_for_status(self):
                return None
        return R()

    monkeypatch.setattr('requests.post', fake_post)
    app.send_telegram_message('token123', '12345', 'Hello')
    assert 'token123' in calls['url']
    assert calls['json']['chat_id'] == '12345'


def test_send_telegram_file(monkeypatch, tmp_path):
    calls = {}
    f = tmp_path / 'file.txt'
    f.write_text('x')

    def fake_post(url, data=None, files=None, timeout=None, **kwargs):
        calls['url'] = url
        calls['data'] = data
        calls['files'] = files
        class R:
            def raise_for_status(self):
                return None
        return R()

    monkeypatch.setattr('requests.post', fake_post)
    app.send_telegram_file('token123', '12345', f)
    assert 'sendDocument' in calls['url']
    assert calls['data']['chat_id'] == '12345'
