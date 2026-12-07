
# Hot Boyz Dealership

![Hot Boyz Dealership](website/assets/dealership-banner.png)

## Project Overview

Hot Boyz Dealership is a vehicle inventory management
system developed for our CIST-3470 Application Development
class at Stockton University.

The application allows users to display, add, update,
and delete vehicle records.

## Project 1

The original application uses a console-based interface
and a CSV file to store vehicle information.

## Final Group Project

The final application improves the original program by
introducing a graphical user interface and a SQLite
database for persistent data storage.

### Features

- Graphical user interface using Tkinter
- Create, Read, Update, and Delete operations
- SQLite database storage
- Vehicle inventory table
- Input validation
- Record selection
- Delete confirmation
- Automatic inventory refresh

## Technologies Used

- Python
- Tkinter
- SQLite
- CSV
- HTML and CSS
- Git and GitHub

## Getting Started

Clone the repository:

git clone https://github.com/bigmonkeykilla/teamproject_cars.git

Navigate to the repository:

cd teamproject_cars

### Run the Original Application

    python firstproject/car_managerv2.py

### Set Up the Final Application

If the database has not been created, run:

    python finalproject/create_db.py
    python finalproject/import_cars.py

### Run the Final Application

    python finalproject/car_dealership.py

## Database Structure

| Column | Data Type |
| --- | --- |
| car_id | INTEGER PRIMARY KEY |
| model | TEXT |
| year | INTEGER |
| condition | TEXT |

## Project Structure

    teamproject_cars/
    ├── firstproject/
    │   ├── car_managerv2.py
    │   └── cars_info.csv
    ├── finalproject/
    │   ├── create_db.py
    │   ├── database.py
    │   ├── import_cars.py
    │   ├── test_database.py
    │   ├── car_dealership.py
    │   ├── cars.db
    │   └── requirements.txt
    ├── archive/
    ├── CarDealer/
    ├── website/
    ├── design/
    ├── ab_testing/
    ├── presentation/
    ├── .gitignore
    └── README.md

## A/B Testing

The purpose of our A/B test is to compare the user
experience of the original console application with
the final graphical application.

- Version A: Console application with CSV storage
- Version B: GUI application with SQLite storage

Testing results will be documented after data collection
and analysis are completed.

## Team Members

- John Fernan
- Tai Tran
- Daniel Nguyen
- Brianna Nguyen

## Course

CIST-3470 Application Development @ Stockton University
