# Car Dealership Inventory Management System
import tkinter as tk
from tkinter import ttk, messagebox
import database
import sqlite3

# Import optional text-to-speech library
try:
    import pyttsx3
    voice_available = True
except ImportError:
    voice_available = False

db_connection = database.get_connection()

# Colors
BACKGROUND = "#101410"
PANEL = "#1B231B"
GREEN = "#A4FF3C"
WHITE = "#F4F6F2"
ORANGE = "#FF9C25"

selected_car_id = None


# Display a status message
def show_status(message):
    status_label.config(text=message)

# Display a status message and provide voice feedback
def show_status(message):
    status_label.config(text=message)
    window.update_idletasks()
    speak(message)

# Display all cars in the table
def list_cars(announce=True):
    for item in car_table.get_children():
        car_table.delete(item)

    cars = database.get_cars(db_connection)

    for car in cars:
        car_table.insert("", tk.END, values=car)

    count_label.config(text=f"{len(cars)} vehicles")

    if announce:
        show_status(f"Displaying {len(cars)} vehicles.")

# Clear all input fields
def clear_fields():
    global selected_car_id

    model_entry.delete(0, tk.END)
    year_entry.delete(0, tk.END)
    condition_entry.set("")

    selected_car_id = None

# Read a message aloud if voice feedback is enabled
def speak(message):
    if voice_available and voice_on.get():
        try:
            engine = pyttsx3.init()
            engine.say(message)
            engine.runAndWait()
        except Exception as error:
            print(f"Voice feedback error: {error}")

    for item in car_table.selection():
        car_table.selection_remove(item)

    model_entry.focus_set()

# Validate the user's input
def get_car_info():
    model = model_entry.get().strip()
    year = year_entry.get().strip()
    condition = condition_entry.get().strip()

    if not model or not year or not condition:
        messagebox.showwarning(
            "Missing Information",
            "Please fill in all fields."
        )
        return None

    if not year.isascii() or not year.isdigit() or len(year) != 4:
        messagebox.showwarning(
            "Invalid Year",
            "Please enter a four-digit year."
        )
        return None

    return model, int(year), condition


# CREATE - Add a car
def add_car():
    car = get_car_info()

    if car is None:
        return

    model, year, condition = car

    added_count = database.add_car(
        db_connection, model, year, condition
    )

    if added_count > 0:
        clear_fields()
        list_cars(announce=False)
        show_status(f"{model} was added successfully.")


# Select a car from the table
def select_car(event):
    global selected_car_id

    selection = car_table.selection()

    if not selection:
        return

    car = car_table.item(selection[0], "values")

    selected_car_id = int(car[0])

    model_entry.delete(0, tk.END)
    model_entry.insert(0, car[1])

    year_entry.delete(0, tk.END)
    year_entry.insert(0, car[2])

    condition_entry.set(car[3])

    show_status(f"Selected {car[1]}.")


# UPDATE - Modify a selected car
def update_car():
    if selected_car_id is None:
        messagebox.showwarning(
            "Select a Car",
            "Please select a car to update."
        )
        return

    car = get_car_info()

    if car is None:
        return

    model, year, condition = car

    updated_count = database.update_car(
        db_connection,
        selected_car_id,
        model,
        year,
        condition
    )

    clear_fields()
    list_cars()

    if updated_count > 0:
        show_status(f"{model} was updated successfully.")
    else:
        show_status("Car not found.")


# DELETE - Remove a selected car
def delete_car():
    if selected_car_id is None:
        messagebox.showwarning(
            "Select a Car",
            "Please select a car to delete."
        )
        return

    car = database.find_car(
        db_connection, selected_car_id
    )

    if car is None:
        clear_fields()
        list_cars()
        show_status("Car not found.")
        return

    confirmation = messagebox.askyesno(
        "Delete Car",
        f"Are you sure you want to delete {car[1]}?"
    )

    if confirmation:
        deleted_count = database.delete_car(
            db_connection, selected_car_id
        )

        clear_fields()
        list_cars()

        if deleted_count > 0:
            show_status(f"{car[1]} was deleted.")
        else:
            show_status("Car not found.")

    else:
        show_status("Deletion canceled.")


# Refresh the inventory
def refresh_cars():
    clear_fields()
    list_cars()


# Close the database and application
def exit_program():
    db_connection.close()
    window.destroy()


# Display database errors
def handle_callback_error(exc_type, exc_value, traceback):
    if isinstance(exc_value, sqlite3.Error):
        db_connection.rollback()

        messagebox.showerror(
            "Database Error", str(exc_value)
        )
    else:
        messagebox.showerror(
            "Application Error", str(exc_value)
        )


# Create the main window
window = tk.Tk()
window.title("Hot Boyz Dealership")
window.geometry("1000x780")
window.minsize(760, 650)
window.configure(bg=BACKGROUND)

window.protocol("WM_DELETE_WINDOW", exit_program)
window.report_callback_exception = handle_callback_error


# Configure ttk styles
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background=PANEL,
    foreground=WHITE,
    fieldbackground=PANEL,
    rowheight=30,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background="#303A30",
    foreground=GREEN,
    font=("Arial", 10, "bold")
)

style.map(
    "Treeview",
    background=[("selected", "#45652A")],
    foreground=[("selected", WHITE)]
)


# Header
header_frame = tk.Frame(window, bg=BACKGROUND)
header_frame.pack(fill="x", padx=25, pady=(20, 10))

title_label = tk.Label(
    header_frame,
    text="HOT BOYZ DEALERSHIP",
    font=("Arial", 23, "bold"),
    fg=GREEN,
    bg=BACKGROUND
)
title_label.pack(anchor="w")

subtitle_label = tk.Label(
    header_frame,
    text="Vehicle Inventory Management System",
    font=("Arial", 11),
    fg=WHITE,
    bg=BACKGROUND
)
subtitle_label.pack(anchor="w")


# Vehicle input section
input_frame = tk.LabelFrame(
    window,
    text="Vehicle Information",
    font=("Arial", 11, "bold"),
    fg=GREEN,
    bg=PANEL,
    padx=15,
    pady=10
)
input_frame.pack(fill="x", padx=25, pady=10)

input_frame.columnconfigure(1, weight=1)

tk.Label(
    input_frame,
    text="Car Model:",
    bg=PANEL,
    fg=WHITE
).grid(row=0, column=0, padx=10, pady=6, sticky="w")

model_entry = ttk.Entry(
    input_frame,
    font=("Arial", 11)
)
model_entry.grid(
    row=0, column=1, padx=10, pady=6, sticky="ew"
)

tk.Label(
    input_frame,
    text="Year:",
    bg=PANEL,
    fg=WHITE
).grid(row=1, column=0, padx=10, pady=6, sticky="w")

year_entry = ttk.Entry(
    input_frame,
    font=("Arial", 11)
)
year_entry.grid(
    row=1, column=1, padx=10, pady=6, sticky="ew"
)

tk.Label(
    input_frame,
    text="Condition:",
    bg=PANEL,
    fg=WHITE
).grid(row=2, column=0, padx=10, pady=6, sticky="w")

condition_entry = ttk.Combobox(
    input_frame,
    values=["New", "Excellent", "Good", "Fair", "Poor"],
    font=("Arial", 11)
)
condition_entry.grid(
    row=2, column=1, padx=10, pady=6, sticky="ew"
)


# Button section
button_frame = tk.Frame(window, bg=BACKGROUND)
button_frame.pack(fill="x", padx=25, pady=5)


def create_button(text, command, color="#303A30",
                  text_color=WHITE):

    button = tk.Button(
        button_frame,
        text=text,
        command=command,
        bg=color,
        fg=text_color,
        font=("Arial", 10, "bold"),
        relief="flat",
        cursor="hand2",
        padx=10,
        pady=8
    )

    button.pack(
        side="left",
        fill="x",
        expand=True,
        padx=3
    )

    return button


create_button("Add Car", add_car, GREEN, BACKGROUND)
create_button("Update Car", update_car)
create_button("Delete Car", delete_car, "#743A32")
create_button("List Cars", refresh_cars)
create_button("Clear", clear_fields)
create_button("Exit", exit_program)


# Inventory heading
inventory_header = tk.Frame(window, bg=BACKGROUND)
inventory_header.pack(fill="x", padx=25, pady=(15, 5))

tk.Label(
    inventory_header,
    text="Vehicle Inventory",
    font=("Arial", 14, "bold"),
    bg=BACKGROUND,
    fg=WHITE
).pack(side="left")

count_label = tk.Label(
    inventory_header,
    text="0 vehicles",
    font=("Arial", 10),
    bg=BACKGROUND,
    fg=ORANGE
)
count_label.pack(side="right")


# Inventory table
table_frame = tk.Frame(window, bg=BACKGROUND)
table_frame.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=5
)

car_table = ttk.Treeview(
    table_frame,
    columns=("id", "model", "year", "condition"),
    show="headings",
    selectmode="browse"
)

car_table.heading("id", text="ID")
car_table.heading("model", text="Car Model")
car_table.heading("year", text="Year")
car_table.heading("condition", text="Condition")

car_table.column("id", width=60, anchor="center", stretch=False)
car_table.column("model", width=350)
car_table.column("year", width=100, anchor="center")
car_table.column("condition", width=150, anchor="center")

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=car_table.yview
)

car_table.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")
car_table.pack(side="left", fill="both", expand=True)

car_table.bind("<<TreeviewSelect>>", select_car)



# Status section
status_frame = tk.Frame(window, bg=PANEL)
status_frame.pack(
    side="bottom",
    fill="x",
    padx=25,
    pady=(10, 15),
    before=table_frame
)

status_label = tk.Label(
    status_frame,
    text="Ready",
    fg=GREEN,
    bg=PANEL,
    font=("Arial", 10),
    padx=10,
    pady=8
)
status_label.pack(side="left")

# SQLite database label
tk.Label(
    status_frame,
    text="SQLite Database",
    fg=WHITE,
    bg=PANEL,
    font=("Arial", 10),
    padx=10
).pack(side="right")

# Optional voice feedback
voice_on = tk.BooleanVar(value=voice_available)

voice_checkbox = tk.Checkbutton(
    status_frame,
    text="Voice Feedback",
    variable=voice_on,
    bg=PANEL,
    fg=WHITE,
    selectcolor=BACKGROUND,
    activebackground=PANEL,
    activeforeground=GREEN,
    font=("Arial", 10),
    state="normal" if voice_available else "disabled"
)
voice_checkbox.pack(side="right", padx=10)



# Display inventory when the application starts
list_cars()

model_entry.focus_set()

window.mainloop()
