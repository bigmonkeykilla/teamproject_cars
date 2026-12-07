#IMPORTS CSV FILE INTO DATABASE
import csv
import os
import database

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

CSV_FILE = os.path.join(
    SCRIPT_DIR, "..", "firstproject", "cars_info.csv"
)

db_connection = database.get_connection()

try:
    existing_cars = database.get_cars(db_connection)

    if len(existing_cars) > 0:
        print("The database already contains cars.")
        print("Import canceled to prevent duplicate records.")

    else:
        imported_count = 0

        with open(CSV_FILE, "r", newline="",
                  encoding="utf-8-sig") as file:

            reader = csv.reader(file)

            for car in reader:
                if len(car) == 3:
                    model = car[0]
                    year = int(car[1])
                    condition = car[2]

                    imported_count += database.add_car(
                        db_connection,
                        model,
                        year,
                        condition
                    )

        print(f"{imported_count} cars were imported successfully.")

finally:
    db_connection.close()
