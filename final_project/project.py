from tabulate import tabulate
from datetime import date
import csv
import sys
import os


# =========================
# MAIN
# =========================

def main():

    InitializeDatabaseFile()

    while True:

        print("=====================================")
        print("Welcome to Personal Database Manager")
        print("=====================================")
        print("1. Create new Database")
        print("2. View Database")
        print("3. Delete Database")
        print("4. Insert Row in Database")
        print("5. Update Row in Database")
        print("6. Delete Row in Database")
        print("7. Exit program")

        choice = input("Choose option: ")

        try:
            choice = int(choice)
        except ValueError:
            print("Invalid option!")
            continue

        if choice == 1:
            CreateNewDatabase()

        elif choice == 2:
            ViewDatabase()

        elif choice == 3:
            DeleteDatabaseFiles()

        elif choice == 4:
            InsertRowDatabase()

        elif choice == 5:
            UpdateRowDatabase()

        elif choice == 6:
            DeleteRowDatabase()

        elif choice == 7:
            print("Thank you for using my program!")
            break

        else:
            print("Invalid option!")


# =========================
# INIT DATABASE LIST FILE
# =========================

def InitializeDatabaseFile():

    try:
        with open("Database_list.csv", "r", newline="") as database_file:
            reader = list(csv.reader(database_file))

            if len(reader) == 0:
                raise FileNotFoundError

    except FileNotFoundError:

        with open("Database_list.csv", "w", newline="") as database_file:
            writer = csv.writer(database_file)

            writer.writerow([
                "ID",
                "Date Created",
                "Name",
                "Description"
            ])


# =========================
# SAVE DATABASE INFO
# =========================

def SaveDatabaseFiles(file_name, description):

    database_id = 0

    with open("Database_list.csv", "r", newline="") as database_list:
        reader = csv.DictReader(database_list)

        for row in reader:
            database_id = int(row["ID"])

    database_id += 1

    with open("Database_list.csv", "a", newline="") as database_list:

        writer = csv.DictWriter(
            database_list,
            fieldnames=["ID", "Date Created", "Name", "Description"]
        )

        writer.writerow({
            "ID": database_id,
            "Date Created": date.today(),
            "Name": file_name,
            "Description": description
        })


# =========================
# SEARCH DATABASE
# =========================

def SearchDatabaseFiles(file_name):

    with open("Database_list.csv", "r", newline="") as database_list:
        reader = csv.DictReader(database_list)

        for row in reader:
            if row["Name"] == file_name:
                return True

    return False


# =========================
# REUSABLE INPUT FUNCTION )
# =========================

def GetValidDatabaseName():
    while True:

        file_name = input("File name (-1 to exit): ").strip()

        if file_name == "-1":
            return None

        if SearchDatabaseFiles(file_name):
            return file_name

        print("File was not found")


# =========================
# CREATE DATABASE
# =========================

def CreateNewDatabase():

    while True:

        file_name = input("Name of the file (-1 to exit): ").strip()

        if file_name == "-1":
            return

        if SearchDatabaseFiles(file_name):
            print("File name already exists!")
        else:
            break

    description = input("What is the description of your database: ")

    print("List all field names (recommended to start with ID).")

    column_number = 1
    fields = []

    while True:

        name = input(f"{column_number} Column (-1 to finish): ")

        if name == "-1":
            break

        fields.append(name)
        column_number += 1

    with open(file_name + ".csv", "w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(fields)

    SaveDatabaseFiles(file_name, description)


# =========================
# VIEW DATABASE LIST
# =========================

def ViewAllDatabases():

    with open("Database_list.csv", "r", newline="") as csv_file:
        reader = list(csv.reader(csv_file))

    headers = reader[0]
    data = reader[1:]

    print(tabulate(data, headers=headers, tablefmt="rounded_grid"))


# =========================
# VIEW SINGLE DATABASE
# =========================

def ViewDatabase():

    ViewAllDatabases()

    file_name = GetValidDatabaseName()
    if file_name is None:
        return

    with open(file_name + ".csv", "r", newline="") as csv_file:
        reader = list(csv.reader(csv_file))

    headers = reader[0]
    data = reader[1:]

    print(tabulate(data, headers=headers, tablefmt="rounded_grid"))


# =========================
# INSERT ROW
# =========================

def InsertRowDatabase():

    ViewAllDatabases()

    file_name = GetValidDatabaseName()
    if file_name is None:
        return

    with open(file_name + ".csv", "r", newline="") as csv_file:
        reader = list(csv.reader(csv_file))

    headers = reader[0]

    new_row = []

    for column in headers:
        value = input(f"{column}: ")
        new_row.append(value)

    with open(file_name + ".csv", "a", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(new_row)


# =========================
# DELETE DATABASE FILE
# =========================

def DeleteDatabaseFiles():

    file_name = GetValidDatabaseName()
    if file_name is None:
        return

    # 1. Remove CSV file
    try:
        os.remove(file_name + ".csv")
    except FileNotFoundError:
        print("File already missing.")

    # 2. Remove from Database_list.csv
    rows = []

    with open("Database_list.csv", "r", newline="") as database_list:
        reader = csv.DictReader(database_list)

        for row in reader:
            if row["Name"] != file_name:
                rows.append(row)

    with open("Database_list.csv", "w", newline="") as database_list:
        fieldnames = ["ID", "Date Created", "Name", "Description"]

        writer = csv.DictWriter(database_list, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"{file_name} deleted successfully.")


# =========================
# UPDATE ROW
# =========================

def UpdateRowDatabase():

    file_name = GetValidDatabaseName()
    if file_name is None:
        return

    row_id = input("ID of row to update: ")

    with open(file_name + ".csv", "r", newline="") as csv_file:
        reader = list(csv.reader(csv_file))

    headers = reader[0]
    data = reader[1:]

    updated_data = []

    for row in data:

        if row[0] == row_id:
            print("Updating row...")

            new_row = []

            for i in range(len(headers)):
                value = input(f"{headers[i]} ({row[i]}): ")
                new_row.append(value)

            updated_data.append(new_row)

        else:
            updated_data.append(row)

    with open(file_name + ".csv", "w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(headers)
        writer.writerows(updated_data)


# =========================
# DELETE ROW
# =========================

def DeleteRowDatabase():

    file_name = GetValidDatabaseName()
    if file_name is None:
        return

    row_id = input("ID of row to delete: ")

    with open(file_name + ".csv", "r", newline="") as csv_file:
        reader = list(csv.reader(csv_file))

    headers = reader[0]
    data = reader[1:]

    filtered_data = []

    for row in data:
        if row[0] != row_id:
            filtered_data.append(row)

    with open(file_name + ".csv", "w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(headers)
        writer.writerows(filtered_data)


# =========================
# RUN PROGRAM
# =========================

if __name__ == "__main__":
    main()
