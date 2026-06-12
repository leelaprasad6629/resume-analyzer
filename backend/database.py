import json
import os
import sqlite3
from typing import Dict

DB_PATH = os.getenv("ATS_ANALYZER_DB", "ats_analyzer.db")

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    filename TEXT,
    jd_text TEXT,
    report_json TEXT
)
"""


def get_connection():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.execute(CREATE_TABLE_SQL)
    return conn


def save_report(filename: str, jd_text: str, report: Dict[str, object]) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO reports (filename, jd_text, report_json) VALUES (?, ?, ?)",
        (filename, jd_text, json.dumps(report)),
    )
    conn.commit()
    report_id = cursor.lastrowid
    conn.close()
    return report_id
