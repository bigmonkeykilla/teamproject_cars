# CRUD OPERATIONS FOR CARS DATABASE

import sqlite3
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(SCRIPT_DIR, "cars.db")


def get_connection():
    return sqlite3.connect(DB_FILE)


# READ - Retrieve all cars
def get_cars(my_db_connection):
    my_cursor = my_db_connection.cursor()

    my_cursor.execute("""
        SELECT car_id, model, year, condition
        FROM cars
        ORDER BY car_id
    """)

    my_cars = my_cursor.fetchall()
    my_cursor.close()

    return my_cars


# CREATE - Add a new car
def add_car(my_db_connection, my_db_model,
            my_db_year, my_db_condition):

    my_cursor = my_db_connection.cursor()

    my_cursor.execute("""
        INSERT INTO cars (model, year, condition)
        VALUES (?, ?, ?)
    """, (my_db_model, my_db_year, my_db_condition))

    inserted_count = my_cursor.rowcount

    my_db_connection.commit()
    my_cursor.close()

    return inserted_count


# Find a specific car by its ID
def find_car(my_db_connection, my_db_car_id):
    my_cursor = my_db_connection.cursor()

    my_cursor.execute("""
        SELECT car_id, model, year, condition
        FROM cars
        WHERE car_id = ?
    """, (my_db_car_id,))

    my_car = my_cursor.fetchone()
    my_cursor.close()

    return my_car


# UPDATE - Modify an existing car
def update_car(my_db_connection, my_db_car_id,
               my_db_new_model, my_db_new_year,
               my_db_new_condition):

    my_cursor = my_db_connection.cursor()

    my_cursor.execute("""
        UPDATE cars
        SET model = ?, year = ?, condition = ?
        WHERE car_id = ?
    """, (my_db_new_model, my_db_new_year,
          my_db_new_condition, my_db_car_id))

    updated_count = my_cursor.rowcount

    my_db_connection.commit()
    my_cursor.close()

    return updated_count


# DELETE - Remove a car
def delete_car(my_db_connection, my_db_car_id):
    my_cursor = my_db_connection.cursor()

    my_cursor.execute("""
        DELETE FROM cars
        WHERE car_id = ?
    """, (my_db_car_id,))

    deleted_count = my_cursor.rowcount
    my_db_connection.commit()
    my_cursor.close()

    return deleted_count
