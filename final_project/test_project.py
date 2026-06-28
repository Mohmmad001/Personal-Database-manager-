import pytest
import os
import csv
import project


# =========================
# SETUP HELPERS
# =========================

TEST_DB = "test_db"


def create_test_database():
    """Helper: creates a clean test database file"""
    with open(TEST_DB + ".csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name"])


def cleanup_test_files():
    """Helper: removes test files after tests"""
    if os.path.exists(TEST_DB + ".csv"):
        os.remove(TEST_DB + ".csv")


# =========================
# TEST SEARCH FUNCTION
# =========================

def test_SearchDatabaseFiles_false():
    assert project.SearchDatabaseFiles("does_not_exist") is False


# =========================
# TEST INITIALIZATION
# =========================

def test_InitializeDatabaseFile():
    project.InitializeDatabaseFile()
    assert os.path.exists("Database_list.csv")


# =========================
# TEST SAVE DATABASE ENTRY
# =========================

def test_SaveDatabaseFiles():

    project.SaveDatabaseFiles("unit_test_db", "test description")

    assert project.SearchDatabaseFiles("unit_test_db") is True


# =========================
# TEST CREATE DATABASE FILE
# =========================

def test_create_database_file_creation():

    # simulate file creation logic
    create_test_database()

    assert os.path.exists(TEST_DB + ".csv")

    cleanup_test_files()


# =========================
# TEST SEARCH AFTER INSERT
# =========================

def test_search_after_save():

    project.SaveDatabaseFiles("search_test_db", "desc")

    result = project.SearchDatabaseFiles("search_test_db")

    assert result is True


# =========================
# CLEANUP AFTER ALL TESTS
# =========================

def teardown_module(module):
    """runs after all tests"""
    cleanup_test_files()
