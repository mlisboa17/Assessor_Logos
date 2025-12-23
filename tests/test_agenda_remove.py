import sys
import subprocess
import json
from pathlib import Path


def run_cli(args, input_text=None):
    return subprocess.run([sys.executable, '-m', 'app'] + args, check=True, capture_output=True, text=True, input=input_text)


def test_agenda_remove_success_and_not_found(tmp_path):
    db = tmp_path / 'agenda.json'
    # add event
    proc = run_cli(['agenda', 'add', 'consulta quinta as 11 horas', '--yes', '--db', str(db)])
    assert 'Salvo.' in proc.stdout
    data = json.loads(db.read_text(encoding='utf-8'))
    assert len(data) == 1
    ev = data[0]
    ev_id = ev['id']
    # remove
    proc2 = run_cli(['agenda', 'remove', str(ev_id), '--db', str(db)])
    assert 'Removido.' in proc2.stdout
    data2 = json.loads(db.read_text(encoding='utf-8'))
    assert len(data2) == 0
    # try remove again
    proc3 = subprocess.run([sys.executable, '-m', 'app', 'agenda', 'remove', str(ev_id), '--db', str(db)], capture_output=True, text=True)
    assert 'Evento não encontrado.' in proc3.stdout
    assert proc3.returncode == 1