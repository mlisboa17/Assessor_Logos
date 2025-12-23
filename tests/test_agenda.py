import sys
import subprocess
import json
from pathlib import Path
from datetime import datetime, timedelta
from app import parse_agenda_text, UTC


def run_cli(args, input_text=None):
    return subprocess.run([sys.executable, '-m', 'app'] + args, check=True, capture_output=True, text=True, input=input_text)


def test_parse_relative_weekday():
    # assume ref is Monday 2025-12-15
    ref = datetime(2025, 12, 15, 12, 0, tzinfo=UTC)
    parsed = parse_agenda_text('medico quinta feira as 16 horas', ref=ref)
    assert parsed['title'].startswith('medico')
    assert parsed['start'].hour == 16
    # next Thursday from 2025-12-15 is 2025-12-18
    assert parsed['start'].date().isoformat() == '2025-12-18'


def test_cli_agenda_add_yes(tmp_path):
    db = tmp_path / 'agenda.json'
    proc = run_cli(['agenda', 'add', 'consulta quinta as 11 horas', '--yes', '--db', str(db)])
    assert 'Salvo.' in proc.stdout
    data = json.loads(db.read_text(encoding='utf-8'))
    assert len(data) == 1
    ev = data[0]
    assert 'consulta' in ev['title']
    assert 'start' in ev


def test_cli_agenda_add_interactive_confirm_and_cancel(tmp_path):
    db = tmp_path / 'agenda2.json'
    # confirm
    proc = run_cli(['agenda', 'add', 'dentista dia 25 as 16:00', '--db', str(db)], input_text='y\n')
    assert 'Salvo.' in proc.stdout
    # cancel
    proc2 = subprocess.run([sys.executable, '-m', 'app', 'agenda', 'add', 'dentista dia 26 as 16:00', '--db', str(db)], input='n\n', capture_output=True, text=True)
    assert 'Cancelado.' in proc2.stdout