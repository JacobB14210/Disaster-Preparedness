import sqlite3

def showRecordsTable():
    conn = sqlite3.connect("households.db")
    cursor = conn.curosr()

    cursor.execute("SELECT id, address FROM households")