import sqlite3


def get_connection():
    return sqlite3.connect("gym.db")

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # ----------------------------
    # 1. Staff sign-in table
    # ----------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS staff_sign_in (
        name TEXT NOT NULL,
        date TEXT DEFAULT (DATE('now')),
        start_time TEXT NOT NULL,
        end_time TEXT NOT NULL,
        hours REAL
    )
    """)

    # ----------------------------
    # 2. Equipment table
    # ----------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS equipment (
        record_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id TEXT NOT NULL,
        name TEXT NOT NULL,
        equipment TEXT NOT NULL,
        date TEXT DEFAULT (DATE('now')),
        borrowed_time TEXT,
        return_time TEXT
    )
    """)

    # ----------------------------
    # 3. Headcount table
    # ----------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS headcount (
        record_id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        count INTEGER NOT NULL
    )
    """)

    # ----------------------------
    # 4. Staff account table
    # ----------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS staff_accounts (
        name TEXT PRIMARY KEY,
        password TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()

