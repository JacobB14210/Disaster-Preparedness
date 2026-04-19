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

        match menuChoice:
            case "1":
                print("1")
            case "2":
                print("2")
            case "3":
                print("3")
            case "4":
                print("4")
            case "5":
                return
            case _:
                print("Invalid selection")
                
    print("Exiting Application")
                
    
if __name__ == "__main__":
    createTable()
    showMenu()