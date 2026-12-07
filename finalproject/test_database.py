import database

db_connection = database.get_connection()

try:
    cars = database.get_cars(db_connection)

    print("CURRENT INVENTORY")
    print("-----------------")

    for car in cars:
        print(car)

    print(f"\nTotal cars: {len(cars)}")

finally:
    db_connection.close()
