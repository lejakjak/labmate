import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "labmate.db"


def initialize_database():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS equipment (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                category TEXT NOT NULL,
                total INTEGER NOT NULL CHECK(total >= 0),
                available INTEGER NOT NULL CHECK(available >= 0),
                borrowed INTEGER NOT NULL CHECK(borrowed >= 0),
                damaged INTEGER NOT NULL CHECK(damaged >= 0),
                location TEXT NOT NULL,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
                CHECK(total = available + borrowed + damaged)
            )
        """)

        equipment = [
            ("Arduino Uno", "Mikrokontroler", 15, 10, 4, 1, "Rak A1"),
            ("ESP32", "Mikrokontroler", 20, 14, 5, 1, "Rak A2"),
            ("Multimeter Digital", "Alat Ukur", 10, 7, 2, 1, "Rak B1"),
            ("Oscilloscope", "Alat Ukur", 5, 3, 1, 1, "Rak B2"),
            ("Sensor DHT22", "Sensor", 25, 20, 3, 2, "Rak C1"),
            ("Breadboard", "Komponen", 30, 24, 6, 0, "Rak C2"),
            ("Power Supply", "Alat Praktikum", 8, 6, 1, 1, "Rak D1")
        ]

        cursor.executemany("""
            INSERT OR IGNORE INTO equipment (
                name, category, total, available,
                borrowed, damaged, location
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, equipment)

        conn.commit()

        print("Database berhasil dibuat.")
        print("Lokasi:", DB_PATH)

        rows = cursor.execute(
            "SELECT name, available, total FROM equipment"
        ).fetchall()

        for row in rows:
            print(f"{row[0]}: {row[1]}/{row[2]} tersedia")


if __name__ == "__main__":
    initialize_database()
