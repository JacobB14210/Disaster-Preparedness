import sqlite3

conn = sqlite3.connect("households.db")
cursor = conn.cursor()


def createTable():
    cursor.execute("""
                    CREATE TABLE IF NOT ExISTS households (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        adults INTEGER,
                        children INTEGER,
                        pets TEXT,
                        dogs INTEGER,
                        medication TEXT,
                        refrigeration TEXT,
                        special_needs TEXT,
                        propane TEXT,
                        gas_connection TEXT,
                        address TEXT,
                        phone TEXT,
                        email TEXT,
                        medical_training TEXT,
                        neighbors TEXT,
                        neighbors_key TEXT,
                        newsletter TEXT,
                        use_contact TEXT
                    )
                    """)
    
    print("Created households table")