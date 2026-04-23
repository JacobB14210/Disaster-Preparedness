from DB import getAddressList, getRecordForID
from AddRecord import addNewRecord


def displayRecord(record):
    for column in record.keys():
        if column == "id":
            continue
        print(f"{column}: {record[column]}")


def showRecordsTable():
    rows = getAddressList()

    for row in rows:
        print(f"{row[0]}. {row[1]}")
        
    # Get selected record based on ID
    selection = input("Select address for it record: ")
    print("")
    
    if selection == None:
        return
    
    record = getRecordForID(selection)
    
    displayRecord(record)
    
    # TODO: Ask if user wants to edit selected record
    edit = input("Do you want to edit selected Records? (Y/N): ")
    
    if edit.lower() == "y":
        addNewRecord(True, record["id"])