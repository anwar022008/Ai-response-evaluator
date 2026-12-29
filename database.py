"""SQLite database functions for saving and retrieving evaluations."""

import json
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "data" / "evaluations.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    """Create the evaluations table if it does not already exist."""
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS evaluations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                reviewer TEXT NOT NULL,
                question TEXT NOT NULL,
                response_a TEXT NOT NULL,
                response_b TEXT NOT NULL,
                scores_a TEXT NOT NULL,
                scores_b TEXT NOT NULL,
                total_a INTEGER NOT NULL,
                total_b INTEGER NOT NULL,
                winner TEXT NOT NULL,
                rationale_a TEXT NOT NULL,
                rationale_b TEXT NOT NULL,
                unsupported_a INTEGER NOT NULL DEFAULT 0,
                unsupported_b INTEGER NOT NULL DEFAULT 0,
                notes TEXT NOT NULL DEFAULT ''
            )
            """
        )


def save_evaluation(record: dict) -> int:
    """Insert one evaluation and return its database ID."""
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO evaluations (
                reviewer, question, response_a, response_b,
                scores_a, scores_b, total_a, total_b, winner,
                rationale_a, rationale_b, unsupported_a, unsupported_b, notes
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                record["reviewer"],
                record["question"],
                record["response_a"],
                record["response_b"],
                json.dumps(record["scores_a"]),
                json.dumps(record["scores_b"]),
                record["total_a"],
                record["total_b"],
                record["winner"],
                record["rationale_a"],
                record["rationale_b"],
                int(record["unsupported_a"]),
                int(record["unsupported_b"]),
                record.get("notes", ""),
            ),
        )
        return cursor.lastrowid


def get_all_evaluations():
    """Return all saved evaluations, newest first."""
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM evaluations ORDER BY created_at DESC, id DESC"
        ).fetchall()

    results = []
    for row in rows:
        item = dict(row)
        item["scores_a"] = json.loads(item["scores_a"])
        item["scores_b"] = json.loads(item["scores_b"])
        results.append(item)
    return results

def load_evaluations():
    """Load all saved evaluations."""
    return get_all_evaluations()


def delete_evaluation(evaluation_id):
    """Delete an evaluation by its ID."""
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM evaluations WHERE id = ?",
            (evaluation_id,)
        )