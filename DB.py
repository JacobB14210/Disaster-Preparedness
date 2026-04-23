import sqlite3

conn = sqlite3.connect("households.db")
conn.row_factory = sqlite3.Row
cursor = conn.cursor()


def createTable():
    cursor.execute("""
                    CREATE TABLE IF NOT EXISTS households (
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
    
    conn.commit()
    print("Created households table\n")


def getAddressList():
    cursor.execute("SELECT id, address FROM households")
    rows = cursor.fetchall()
    
    return rows
    

#TODO: Complete for ViewRecords
def getRecordForID(id):
    cursor.execute(f"SELECT * FROM households WHERE id = {id}")
    row = cursor.fetchone()
    
    return dict(row) if row else None


def insertRecord(data):
    cursor.execute("""
                    INSERT INTO households (
                        adults,
                        children,
                        pets,
                        dogs,
                        medication,
                        refrigeration,
                        special_needs,
                        propane,
                        gas_connection,
                        address,
                        phone,
                        email,
                        medical_training,
                        neighbors,
                        neighbors_key,
                        newsletter,
                        use_contact
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, data)
        
    conn.commit()
    print("Added New Record\n")


def updateRecord(id, data):
    cursor.execute(f"""
                   UPDATE households
                   SET
                        adults = ?,
                        children = ?,
                        pets = ?,
                        dogs = ?,
                        medication = ?,
                        refrigeration = ?,
                        special_needs = ?,
                        propane = ?,
                        gas_connection = ?,
                        address = ?,
                        phone = ?,
                        email = ?,
                        medical_training = ?,
                        neighbors = ?,
                        neighbors_key = ?,
                        newsletter = ?,
                        use_contact = ?
                    WHERE id = {id}
                   """, (data))
    
    conn.commit()
    print(f"Upated record with id: {id}\n")


def showTable():
    cursor.execute("SELECT * FROM households")
    
    rows = cursor.fetchall()
    
    for row in rows:
        print(dict(row))
        
    conn.commit()
    print("Displayed table\n")