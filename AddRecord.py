import sqlite3

# TODO: Finish
def addNewRecord():
    conn = sqlite3.connect("households.db")
    cursor = conn.curosr()

    