import sqlite3

def addNewRecord():
    conn = sqlite3.connect("households.db")
    cursor = conn.curosr()

    