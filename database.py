import sqlite3

def create_database():
    connection = sqlite3.connect("scrapconnect.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fabrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            type TEXT,
            colour TEXT,
            quantity TEXT,
            condition TEXT,
            description TEXT
        )
    """)

    cursor.execute("PRAGMA table_info(fabrics)")
    columns = [column[1] for column in cursor.fetchall()]

    if "user_category" not in columns:
        cursor.execute(
            "ALTER TABLE fabrics ADD COLUMN user_category TEXT"
        )
    if "contact" not in columns:
        cursor.execute(
            "ALTER TABLE fabrics ADD COLUMN contact TEXT"
        )
    if "location" not in columns:
        cursor.execute(
            "ALTER TABLE fabrics ADD COLUMN location TEXT"
        )
    if "status" not in columns:
        cursor.execute(
            "ALTER TABLE fabrics ADD COLUMN status TEXT DEFAULT 'Available'"
        )
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fabric_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fabric_id INTEGER,
            requester_name TEXT,
            requester_category TEXT,
            contact TEXT,
            message TEXT,
            request_status TEXT DEFAULT 'Pending'
        )
    """)
    connection.commit()
    connection.close()

create_database()
import sqlite3

def create_database():
    connection = sqlite3.connect("scrapconnect.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fabrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            type TEXT,
            colour TEXT,
            quantity TEXT,
            condition TEXT,
            description TEXT
        )
    """)

    cursor.execute("PRAGMA table_info(fabrics)")
    columns = [column[1] for column in cursor.fetchall()]

    if "user_category" not in columns:
        cursor.execute(
            "ALTER TABLE fabrics ADD COLUMN user_category TEXT"
        )
    if "contact" not in columns:
        cursor.execute(
            "ALTER TABLE fabrics ADD COLUMN contact TEXT"
        )
    if "location" not in columns:
        cursor.execute(
            "ALTER TABLE fabrics ADD COLUMN location TEXT"
        )
    if "status" not in columns:
        cursor.execute(
            "ALTER TABLE fabrics ADD COLUMN status TEXT DEFAULT 'Available'"
        )
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fabric_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fabric_id INTEGER,
            requester_name TEXT,
            requester_category TEXT,
            contact TEXT,
            message TEXT,
            request_status TEXT DEFAULT 'Pending'
        )
    """)
    connection.commit()
    connection.close()

create_database()