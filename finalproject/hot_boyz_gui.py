"""Hot Boyz Dealership Management System — GUI only."""
import tkinter as tk
from tkinter import ttk

# 1. Main application window
root = tk.Tk()
root.title("Hot Boyz Dealership Management System")
root.geometry("1000x780")
root.minsize(760, 690)

# 2. Theme colors and fonts
BACKGROUND = "#111510"
PANEL = "#1E261B"
FIELD = "#293027"
GREEN = "#B9FA60"
ORANGE = "#FFA477"
WHITE = "#F1F3F0"
MUTED = "#B9C1B7"
FONT = ("Segoe UI", 11)
root.configure(bg=BACKGROUND)

# Tkinter variables connect the form controls to the interface.
model_var = tk.StringVar()
year_var = tk.StringVar()
condition_var = tk.StringVar()
voice_var = tk.BooleanVar(value=False)
status_var = tk.StringVar(value="Ready")
vehicle_count_var = tk.StringVar(value="--")

# 3. Placeholder callbacks — no application or database logic.
def display_vehicles():
    # TODO: Group members implement the display operation.
    status_var.set("Display Vehicles selected — not implemented")


def add_vehicle():
    # TODO: Group members implement the add operation.
    status_var.set("Add Vehicle selected — not implemented")


def update_vehicle():
    # TODO: Group members implement the update operation.
    status_var.set("Update Vehicle selected — not implemented")


def delete_vehicle():
    # TODO: Group members implement the delete operation.
    status_var.set("Delete Vehicle selected — not implemented")


def clear_fields():
    # TODO: Group members implement the clear operation.
    status_var.set("Clear Fields selected — not implemented")


# 4. Reusable widget styling
style = ttk.Style(root)
style.theme_use("clam")
style.configure("Dealership.TCombobox", fieldbackground=FIELD,
                background=FIELD, foreground=WHITE, arrowcolor=GREEN,
                bordercolor=FIELD, padding=7, font=FONT)
style.map("Dealership.TCombobox", fieldbackground=[("readonly", FIELD)],
          foreground=[("readonly", WHITE)],
          selectbackground=[("readonly", FIELD)],
          selectforeground=[("readonly", WHITE)])
root.option_add("*TCombobox*Listbox.background", FIELD)
root.option_add("*TCombobox*Listbox.foreground", WHITE)
root.option_add("*TCombobox*Listbox.selectBackground", GREEN)
root.option_add("*TCombobox*Listbox.selectForeground", BACKGROUND)
style.configure("Treeview", background=PANEL, fieldbackground=PANEL,
                foreground=WHITE, rowheight=30, font=FONT, borderwidth=0)
style.configure("Treeview.Heading", background=FIELD, foreground=GREEN,
                font=("Segoe UI", 11, "bold"), padding=8)
style.map("Treeview", background=[("selected", "#405633")],
          foreground=[("selected", WHITE)])
style.map("Treeview.Heading", background=[("active", FIELD)])

# Helper functions keep labels and buttons visually consistent.
def make_label(parent, text, color=WHITE, size=11, bold=False, bg=BACKGROUND):
    return tk.Label(parent, text=text, bg=bg, fg=color,
                    font=("Segoe UI", size, "bold" if bold else "normal"))


def make_button(parent, text, command, bg=FIELD, fg=WHITE):
    return tk.Button(parent, text=text, command=command, bg=bg, fg=fg,
                     activebackground=bg, activeforeground=fg,
                     font=("Segoe UI", 11, "bold"), relief="flat",
                     borderwidth=0, pady=10, padx=12, cursor="hand2",
                     highlightthickness=0)


# 5. Main layout — the inventory expands when the window is resized.
main = tk.Frame(root, bg=BACKGROUND)
main.pack(fill="both", expand=True, padx=24, pady=18)

# Header and dealership branding.
make_label(main, "HOT BOYZ", GREEN, 25, True).pack(anchor="w")
make_label(main, "DEALERSHIP MANAGEMENT SYSTEM", WHITE, 12, True).pack(anchor="w")
tk.Frame(main, bg="#394632", height=1).pack(fill="x", pady=12)

# Dashboard cards. The count is a placeholder, not a calculated value.
dashboard = tk.Frame(main, bg=BACKGROUND)
dashboard.pack(fill="x", pady=(0, 12))
dashboard.columnconfigure(0, weight=1, uniform="cards")
dashboard.columnconfigure(1, weight=1, uniform="cards")
count_card = tk.Frame(dashboard, bg=PANEL, padx=15, pady=10)
count_card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
make_label(count_card, "Available vehicles", MUTED, bg=PANEL).pack(anchor="w")
tk.Label(count_card, textvariable=vehicle_count_var, bg=PANEL, fg=GREEN,
         font=("Segoe UI", 23, "bold")).pack(anchor="w")
storage_card = tk.Frame(dashboard, bg=PANEL, padx=15, pady=10)
storage_card.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
make_label(storage_card, "Application status", MUTED, bg=PANEL).pack(anchor="w")
make_label(storage_card, "GUI Prototype", ORANGE, 20, True, PANEL).pack(anchor="w")

# 6. Vehicle information form
form = tk.Frame(main, bg=PANEL, padx=16, pady=12)
form.pack(fill="x", pady=(0, 12))
form.columnconfigure(0, weight=1, uniform="form")
form.columnconfigure(1, weight=1, uniform="form")
make_label(form, "Vehicle Information", GREEN, 15, True, PANEL).grid(
    row=0, column=0, columnspan=2, sticky="w", pady=(0, 8))
make_label(form, "Car Model", bg=PANEL).grid(row=1, column=0, sticky="w")
model_entry = tk.Entry(form, textvariable=model_var, bg=FIELD, fg=WHITE,
                       insertbackground=WHITE, relief="flat", font=FONT)
model_entry.grid(row=2, column=0, columnspan=2, sticky="ew", ipady=8, pady=(4, 8))
make_label(form, "Year", bg=PANEL).grid(row=3, column=0, sticky="w")
make_label(form, "Condition", bg=PANEL).grid(row=3, column=1, sticky="w", padx=(6, 0))
year_entry = tk.Entry(form, textvariable=year_var, bg=FIELD, fg=WHITE,
                      insertbackground=WHITE, relief="flat", font=FONT)
year_entry.grid(row=4, column=0, sticky="ew", ipady=8, padx=(0, 6), pady=(4, 10))
# A read-only dropdown keeps condition choices consistent.
condition_box = ttk.Combobox(form, textvariable=condition_var,
                             values=("New", "Excellent", "Good", "Fair", "Poor"),
                             state="readonly", style="Dealership.TCombobox", font=FONT)
condition_box.grid(row=4, column=1, sticky="ew", padx=(6, 0), pady=(4, 10))

# 7. Operation buttons connect to placeholder callbacks above.
make_button(form, "+ Add Vehicle", add_vehicle, GREEN, BACKGROUND).grid(
    row=5, column=0, sticky="ew", padx=(0, 6), pady=(0, 6))
make_button(form, "Update Vehicle", update_vehicle).grid(
    row=5, column=1, sticky="ew", padx=(6, 0), pady=(0, 6))
make_button(form, "Delete Vehicle", delete_vehicle, "#402A22", ORANGE).grid(
    row=6, column=0, sticky="ew", padx=(0, 6))
make_button(form, "Clear Fields", clear_fields).grid(
    row=6, column=1, sticky="ew", padx=(6, 0))

# 8. Inventory header and table
inventory_header = tk.Frame(main, bg=BACKGROUND)
inventory_header.pack(fill="x", pady=(0, 6))
make_label(inventory_header, "Vehicle Inventory", WHITE, 15, True).pack(side="left")
make_button(inventory_header, "Display Vehicles / Refresh", display_vehicles,
            FIELD, GREEN).pack(side="right")

# The footer is packed before the expandable table to keep it visible.
footer = tk.Frame(main, bg=BACKGROUND)
footer.pack(side="bottom", fill="x", pady=(10, 0))
tk.Label(footer, textvariable=status_var, bg=BACKGROUND, fg=GREEN,
         font=FONT, anchor="w").pack(side="left", fill="x", expand=True)
make_button(footer, "Exit", root.destroy).pack(side="right")
# This checkbox stores a preference only; no audio functionality is implemented.
tk.Checkbutton(footer, text="Voice feedback", variable=voice_var,
               bg=BACKGROUND, fg=WHITE, selectcolor=FIELD,
               activebackground=BACKGROUND, activeforeground=WHITE,
               font=FONT, highlightthickness=0).pack(side="right", padx=10)

table_frame = tk.Frame(main, bg=PANEL)
table_frame.pack(fill="both", expand=True)
columns = ("id", "model", "year", "condition")
vehicle_tree = ttk.Treeview(table_frame, columns=columns, show="headings",
                            selectmode="browse", height=5)
vehicle_tree.heading("id", text="Vehicle ID")
vehicle_tree.heading("model", text="Model")
vehicle_tree.heading("year", text="Year")
vehicle_tree.heading("condition", text="Condition")
vehicle_tree.column("id", width=100, minwidth=85, anchor="center", stretch=False)
vehicle_tree.column("model", width=300, minwidth=140, anchor="w")
vehicle_tree.column("year", width=100, minwidth=65, anchor="center", stretch=False)
vehicle_tree.column("condition", width=160, minwidth=100, anchor="w")
scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=vehicle_tree.yview)
vehicle_tree.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
vehicle_tree.pack(side="left", fill="both", expand=True)
# The table starts empty. Group members will connect their own display operation.

# 9. Start the GUI event loop.
model_entry.focus_set()
root.mainloop()
