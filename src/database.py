"""Módulo de banco de dados - Funções para salvar e carregar dados."""
import json
from pathlib import Path
from typing import List, Dict, Any


def save_to_json(db_path: Path, record: dict):
    """Salva um registro no arquivo JSON do banco de dados."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    data = []
    if db_path.exists():
        try:
            data = json.loads(db_path.read_text(encoding="utf-8"))
        except Exception:
            data = []
    data.append(record)
    db_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def load_records(db_path: Path) -> List[Dict[str, Any]]:
    """Carrega todos os registros de um arquivo JSON."""
    if not db_path.exists():
        return []
    try:
        return json.loads(db_path.read_text(encoding="utf-8"))
    except Exception:
        return []
