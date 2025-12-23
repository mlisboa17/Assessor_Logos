import sys
import subprocess
import json
from pathlib import Path


def run_cli(args, input_text=None):
    return subprocess.run([sys.executable, '-m', 'app'] + args, check=True, capture_output=True, text=True, input=input_text)


def test_slang_classify_cli(tmp_path):
    proc = run_cli(["slang", "classify", "Paguei", "a", "luz", "hoje"])
    j = json.loads(proc.stdout)
    assert j["termo"] == "luz"
    assert j["id"] == 1
    assert j["tipo"] in ("DESPESA", "RECEITA", "DINHEIRO_GERAL") or j["tipo"].lower().startswith("des")
