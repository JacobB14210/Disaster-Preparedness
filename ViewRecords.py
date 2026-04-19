import sqlite3

# TODO: Finish
def showRecordsTable():
    conn = sqlite3.connect("households.db")
    cursor = conn.curosr()

    cursor.execute("SELECT id, address FROM households")