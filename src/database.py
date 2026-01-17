import sqlite3
from sqlite3 import Connection
from sqlite3 import Cursor

def get_connection():
    return sqlite3.connect("db/clinical.db")


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS participants (
            participant_id INTEGER PRIMARY KEY,
            age INTEGER,
            gender TEXT,
            trial_id TEXT,
            enrollment_date TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_participant(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO participants 
        (participant_id, age, gender, trial_id, enrollment_date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        int(data["participant_id"]),
        int(data["age"]),
        data["gender"].upper(),
        data["trial_id"],
        data["enrollment_date"]
    ))

    conn.commit()
    conn.close()

def fetch_by_trial(trial_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM participants WHERE trial_id = ?",
        (trial_id,)
    )

    rows = cursor.fetchall()
    conn.close()

    return rows


def clear_participants():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM participants")
    conn.commit()
    conn.close()




