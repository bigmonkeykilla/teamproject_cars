# CREATE DATABASE AND TABLE FOR CARS

import sqlite3
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(SCRIPT_DIR, "cars.db")

db_connection = sqlite3.connect(DB_FILE)

db_cursor = db_connection.cursor()

db_cursor.execute("""
    CREATE TABLE IF NOT EXISTS cars (
        car_id INTEGER PRIMARY KEY,
        model TEXT NOT NULL,
        year INTEGER NOT NULL,
        condition TEXT NOT NULL
    )
""")

db_connection.commit()
db_cursor.close()
db_connection.close()

print("The car dealership database and table are ready.")
