from DB import createTable
from ViewRecords import showRecordsTable
from AddRecord import addNewRecord
from ImportExportCSV import CSVImport, CSVExport


def showMenu():
    menuChoice = None
    
    while menuChoice != 5:
        print("Main Menu")
        print("1. View Record")
        print("2. Add New Record")
        print("3. Import CSV of Records")
        print("4. Export CSV of Records")
        print("5. Quit")
        
        menuChoice = input("Select a number for menu option: ")
        print("")
        
        match menuChoice:
            case "1":
                # TODO: Implement View Record
                showRecordsTable()
            case "2":
                addNewRecord(False, None)
            case "3":
                # TODO: Implement Import CSV
                print("3")
            case "4":
                # TODO: Implement Export CSV
                print("4")
            case "5":
                print("Exiting Application")
                return
            case _:
                print("Invalid selection")
                
    
if __name__ == "__main__":
    createTable()
    showMenu()