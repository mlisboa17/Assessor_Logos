"""Módulo de banco de dados SQLite - Versão mais confiável."""
import sqlite3
import json
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime, UTC
from contextlib import contextmanager

# Caminho do banco de dados
DB_PATH = Path("data/logos.db")


@contextmanager
def get_connection():
    """Context manager para conexão com o banco de dados."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Permite acessar colunas por nome
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_database():
    """Inicializa as tabelas do banco de dados."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    with get_connection() as conn:
        cursor = conn.cursor()
        
        # Tabela de finanças
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS finance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                type TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                description TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Tabela de agenda
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS agenda (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                start TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Índices para melhor performance
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_finance_timestamp ON finance(timestamp)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_finance_category ON finance(category)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_agenda_start ON agenda(start)")


def save_finance_record(record: dict) -> int:
    """Salva um registro financeiro e retorna o ID."""
    init_database()
    
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO finance (timestamp, type, category, amount, description)
            VALUES (?, ?, ?, ?, ?)
        """, (
            record.get('timestamp', datetime.now(UTC).isoformat()),
            record.get('type', 'despesa'),
            record.get('category', 'alimentacao'),
            float(record.get('amount', 0)),
            record.get('description', '')
        ))
        return cursor.lastrowid


def save_agenda_record(record: dict) -> int:
    """Salva um registro de agenda e retorna o ID."""
    init_database()
    
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO agenda (title, start)
            VALUES (?, ?)
        """, (
            record.get('title', ''),
            record.get('start', datetime.now(UTC).isoformat())
        ))
        return cursor.lastrowid


def load_finance_records(
    category: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    limit: Optional[int] = None
) -> List[Dict[str, Any]]:
    """Carrega registros financeiros com filtros opcionais."""
    init_database()
    
    query = "SELECT * FROM finance WHERE 1=1"
    params = []
    
    if category:
        query += " AND category = ?"
        params.append(category)
    
    if start_date:
        query += " AND timestamp >= ?"
        params.append(start_date)
    
    if end_date:
        query += " AND timestamp <= ?"
        params.append(end_date)
    
    query += " ORDER BY timestamp DESC"
    
    if limit:
        query += " LIMIT ?"
        params.append(limit)
    
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        rows = cursor.fetchall()
        return [dict(row) for row in rows]


def load_agenda_records(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None
) -> List[Dict[str, Any]]:
    """Carrega registros de agenda com filtros opcionais."""
    init_database()
    
    query = "SELECT * FROM agenda WHERE 1=1"
    params = []
    
    if start_date:
        query += " AND start >= ?"
        params.append(start_date)
    
    if end_date:
        query += " AND start <= ?"
        params.append(end_date)
    
    query += " ORDER BY start ASC"
    
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        rows = cursor.fetchall()
        return [dict(row) for row in rows]


def get_finance_summary(category: Optional[str] = None) -> Dict[str, Any]:
    """Retorna resumo financeiro (total por categoria, etc)."""
    init_database()
    
    query = """
        SELECT 
            category,
            type,
            COUNT(*) as count,
            SUM(amount) as total
        FROM finance
        WHERE 1=1
    """
    params = []
    
    if category:
        query += " AND category = ?"
        params.append(category)
    
    query += " GROUP BY category, type"
    
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        rows = cursor.fetchall()
        return [dict(row) for row in rows]


# Compatibilidade com código antigo (opcional)
def save_to_json(db_path: Path, record: dict):
    """Função de compatibilidade - redireciona para SQLite."""
    if 'category' in record or 'type' in record:
        # É um registro financeiro
        save_finance_record(record)
    elif 'title' in record:
        # É um registro de agenda
        save_agenda_record(record)

