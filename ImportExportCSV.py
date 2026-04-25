import csv
from datetime import datetime
import os
from DB import getAllRows, insertRecord
from Questions import QUESTIONS


HEADER = [
    "ID", "ADULTS", "CHILDREN", "PETS", "DOGS", "MEDICATION",
    "REFRIGERATION", "SPECIAL_NEEDS", "PROPANE", "GAS_CONNECTION",
    "ADDRESS", "PHONE", "EMAIL", "MEDICAL_TRAINING",
    "NEIGHBORS", "NEIGHBORS_KEY", "NEWSLETTER", "USE_CONTACT"
]

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_PATH = os.path.join(BASE_DIR, "input")
OUTPUT_PATH = os.path.join(BASE_DIR, "output")


def checkRow(row):
    print("\nChecking Row")
    
    for q in QUESTIONS["required"]:
        column = q["id"].upper()

        if column not in row:
            print(f"Missing column: {column}")
            continue

        print(f"{column}: {row[column]}")

        # Follow-up
        if "follow-up" in q:
            followColumn = q["follow-up"]["id"].upper()
            print(f"{followColumn}: {row.get(followColumn, '')}")


def buildDataFromRow(row):
    data = []

    # Required
    for q in QUESTIONS["required"]:
        column = q["id"].upper()
        value = row.get(column, "")

        # Cast ints
        if q["type"] == "int" and value != "":
            value = int(value)

        data.append(value)

        # Follow-up
        if "follow-up" in q:
            follow = q["follow-up"]
            followColumn = follow["id"].upper()
            followAnswer = row.get(followColumn, "")

            if follow["type"] == "int" and followAnswer != "":
                followAnswer = int(followAnswer)

            data.append(followAnswer)

    # Optional
    for o in QUESTIONS["optional"]:
        column = o["id"].upper()
        value = row.get(column, "")

        if o["type"] == "int" and value != "":
            value = int(value)

        data.append(value)

    return tuple(data)


def importCSV():
    print("Move CSV file into input folder")
    filename = input("Then type in the filename to import: ")

    # Ensure .csv extension
    if not filename.endswith(".csv"):
        filename += ".csv"

    filepath = os.path.join(INPUT_PATH, filename)

    if not os.path.exists(filepath):
        print(f"File not found: {filepath}\n")
        return

    with open(filepath, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            checkRow(row)  # optional debug

            data = buildDataFromRow(row)
            insertRecord(data)

    print("Import complete\n")


def exportCSV():
    os.makedirs(OUTPUT_PATH, exist_ok=True)

    rows = getAllRows()

    filename = f"export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    filepath = os.path.join(OUTPUT_PATH, filename)

    with open(filepath, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(HEADER)

        for row in rows:
            writer.writerow(row)

    print(f"Export complete → {filepath}\n")