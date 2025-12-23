import sys
import subprocess


def run_cli(args):
    return subprocess.run(
        [sys.executable, "-m", "app"] + args, check=True, capture_output=True, text=True
    )


def test_cli_with_name():
    proc = run_cli(["--name", "Carlos"])
    assert proc.stdout.strip() == "Olá, Carlos!"


def test_cli_default_name():
    proc = run_cli([])
    assert proc.stdout.strip() == "Olá, Mundo!"


def test_cli_unicode_name():
    proc = run_cli(["--name", "Élise"])
    assert "Olá, Élise!" in proc.stdout
