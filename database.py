import sqlite3

DB_NAME = "gym.db"

def connect():
    return sqlite3.connect(DB_NAME)

def setup():
    con = connect()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS members(
        id TEXT PRIMARY KEY,
        name TEXT,
        age INTEGER,
        phone TEXT,
        plan TEXT,
        fees INTEGER,
        join_date TEXT,
        end_date TEXT
    )
    """)



    cur.execute("""
    CREATE TABLE IF NOT EXISTS trainers(
        id TEXT PRIMARY KEY,
        name TEXT,
        specialization TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS attendance(
        trainer_id TEXT,
        date TEXT
    )
    """)

    con.commit()
    con.close()
