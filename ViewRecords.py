from DB import getAddressList, getRecordForID
from AddRecord import addNewRecord


def displayRecord(record):
    """Display the selected record

    Args:
        record (Dictionary): Selected record
    """
    
    for column in record.keys():
        if column == "id":
            continue
        print(f"{column}: {record[column]}")


def showRecordsTable():
    """Show list of records to select from to view

    Returns:
        None: Returns to main manu if user doesn't want to select a record
            or doesn't want to edit selected record
    """
    
    rows = getAddressList()

    for row in rows:
        print(f"{row["id"]}. {row["address"]}")
        
    # Get selected record based on ID
    print("Press enter to return to main menu")
    selection = input("Select address for it's record: ")
    print("")
    
    if selection == None:
        return
    
    record = getRecordForID(selection)
    
    displayRecord(record)
    
    edit = input("Do you want to edit selected record? (Y/N): ")
    
    if edit.lower() == "y":
        addNewRecord(True, record["id"])