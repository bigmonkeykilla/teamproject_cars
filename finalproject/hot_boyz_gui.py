# Hot Boyz Dealership Inventory Management System - GUI Only
import tkinter as tk
from tkinter import ttk

# Colors
BACKGROUND = "#101410"
PANEL = "#1B231B"
GREEN = "#A4FF3C"
WHITE = "#F4F6F2"
ORANGE = "#FF9C25"


# Display a status message
def show_status(message):
    status_label.config(text=message)


# Placeholder callbacks for the main application
# Replace these with the group's application functions.
def add_car():
    show_status("Connect this button to the add_car function.")


def update_car():
    show_status("Connect this button to the update_car function.")


def delete_car():
    show_status("Connect this button to the delete_car function.")


def refresh_cars():
    show_status("Connect this button to the refresh_cars function.")


def clear_fields():
    show_status("Connect this button to the clear_fields function.")


def select_car(event):
    pass


# Close the GUI preview
def exit_program():
    window.destroy()


# Create the main window
window = tk.Tk()
window.title("Hot Boyz Dealership")
window.geometry("1000x740")
window.minsize(760, 580)
window.configure(bg=BACKGROUND)

window.protocol("WM_DELETE_WINDOW", exit_program)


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
    font=("Arial", 11),
    state="readonly"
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


add_button = create_button("Add Car", add_car, GREEN, BACKGROUND)
update_button = create_button("Update Car", update_car)
delete_button = create_button("Delete Car", delete_car, "#743A32")
list_button = create_button("List Cars", refresh_cars)
clear_button = create_button("Clear", clear_fields)
exit_button = create_button("Exit", exit_program)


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
status_frame.pack(fill="x", padx=25, pady=(10, 15))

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

# Optional voice feedback control (no voice processing is implemented)
voice_var = tk.BooleanVar(value=False)
voice_checkbox = tk.Checkbutton(
    status_frame,
    text="Voice Feedback",
    variable=voice_var,
    bg=PANEL,
    fg=WHITE,
    selectcolor=BACKGROUND,
    activebackground=PANEL,
    activeforeground=WHITE
)
voice_checkbox.pack(side="right", padx=10)

model_entry.focus_set()

# Preview the GUI when run directly
if __name__ == "__main__":
    window.mainloop()
