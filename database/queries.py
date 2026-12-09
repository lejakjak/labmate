import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "labmate.db"


def get_equipment(name: str):
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT *
            FROM equipment
            WHERE name LIKE ?
        """, (f"%{name}%",)).fetchall()

        return [dict(row) for row in rows]


def list_equipment():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT *
            FROM equipment
            ORDER BY name
        """).fetchall()

        return [dict(row) for row in rows]


def get_inventory_summary():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row

        row = conn.execute("""
            SELECT
                COUNT(*) AS equipment_types,
                SUM(total) AS total,
                SUM(available) AS available,
                SUM(borrowed) AS borrowed,
                SUM(damaged) AS damaged
            FROM equipment
        """).fetchone()

        return dict(row)
