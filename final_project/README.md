# Personal Database Manager

#### Video Demo: https://youtu.be/y-vJENAefps

## Description

Personal Database Manager is a command-line application written in Python that allows users to create and manage multiple databases using CSV files. The main objective of this project is to simulate some of the basic features of a database management system while relying entirely on Python file handling and standard data structures. Instead of using existing database systems such as SQLite or MySQL, the program stores information inside CSV files, allowing users to understand how databases can be implemented at a lower level.

The project was developed as the final project for CS50's Introduction to Programming with Python. I wanted to build something that required more time and effort than the course problem sets while also allowing me to practice file handling, modular programming, user input validation, and data management.

## Features

The application supports several operations:

* Create new databases.
* Define custom columns for each database.
* View all available databases.
* Display database contents in a table.
* Insert new rows into a database.
* Update existing rows.
* Delete rows from a database.
* Delete entire databases.

Each database is stored as its own CSV file, allowing users to create many different types of databases, such as student records, inventory systems, expense trackers, or personal collections.

## Database Registry

One design decision made during development was creating a central file called `Database_list.csv`.

This file acts as a registry for every database created by the user. Each entry contains:

* Database ID
* Creation date
* Database name
* Database description

Using a separate metadata file makes it possible to display all existing databases without scanning every file in the directory. It also allows the program to maintain information about each database.

When a database is deleted, its corresponding entry is also removed from the registry to keep the system consistent.

## File Structure

### `project.py`

This file contains the entire application. It includes the menu system and all database operations. Functions include:

* Creating databases.
* Viewing databases.
* Searching for databases.
* Inserting rows.
* Updating rows.
* Deleting rows.
* Deleting entire databases.

The application is organized into functions to keep the code modular and easier to maintain.

### `test_project.py`

This file contains the automated tests written using `pytest`.

The tests verify several functions used by the program, including database initialization and searching functionality. Although the program relies heavily on user input and file operations, basic unit tests were implemented to improve reliability.

### `requirements.txt`

This file contains the external dependencies required by the project.

The project uses:

* `tabulate`
* `pytest`

All other modules come from Python's standard library.

### `Database_list.csv`

This file stores metadata about every database created by the user. It is automatically created when the program starts if it does not already exist.

## Libraries Used

Several Python modules were used during development.

* `csv` is used to read and write CSV files.
* `os` is used to delete files.
* `datetime` is used to store creation dates.
* `tabulate` is used to display tables in a readable format.
* `pytest` is used to test selected functions.

Most of these libraries are included with Python, while `tabulate` and `pytest` must be installed separately.

## Design Choices

One of the biggest design decisions was choosing CSV files instead of an actual database engine.

Using CSV files made the project more educational because it required implementing many database operations manually. The program handles searching, updating, deleting, and storing records without relying on external database software.

Another design decision was allowing users to define their own columns. Instead of forcing a fixed structure, each database can have different fields depending on the user's needs.

I also chose to use functions extensively. Many operations share common behavior, such as validating file names or searching for existing databases. Creating reusable functions reduced duplicated code and made the program easier to maintain.

## Challenges

The most difficult part of the project was managing CSV files while keeping the data consistent.

Some functions required reading data, modifying it, and writing it back to the file. Updating and deleting rows were particularly challenging because CSV files cannot be modified directly, requiring the entire file to be rewritten.

Another challenge was handling user input and preventing invalid operations, such as opening databases that do not exist.

Writing automated tests for a program that depends heavily on user input was also challenging. Some functions were easier to test than others because they did not require interaction.

## Conclusion

This project allowed me to apply many concepts learned throughout CS50 Python, including functions, file handling, modules, lists, dictionaries, exceptions, and testing.

Although the program is relatively simple compared to real database systems, it demonstrates how a lightweight database manager can be implemented using only Python and CSV files. The project also provided valuable experience in debugging, program organization, and software design.
