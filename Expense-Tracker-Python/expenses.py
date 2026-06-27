import os
import tkinter as tk
from tkinter import ttk


# ---------------- FUNCTIONS ---------------- #

# Add Expense
def add_expense():

    date = date_entry.get()
    category = category_var.get()
    amount = amount_entry.get()

    if date and category and amount:

        with open("expenses.txt", "a") as file:
            file.write(f"{date},{category},{amount}\n")

        status_label.config(
            text="Expense Added Successfully!",
            fg="#00ff99"
        )

        date_entry.delete(0, tk.END)
        amount_entry.delete(0, tk.END)

        view_expenses()

    else:

        status_label.config(
            text="Please fill all fields!",
            fg="red"
        )


# Delete Expense
def delete_expense():

    selected_item = expenses_tree.selection()

    if selected_item:

        item_text = expenses_tree.item(selected_item, "values")

        date, category, amount = item_text

        with open("expenses.txt", "r") as file:
            lines = file.readlines()

        with open("expenses.txt", "w") as file:

            for line in lines:

                if line.strip() != f"{date},{category},{amount}":
                    file.write(line)

        status_label.config(
            text="Expense Deleted Successfully!",
            fg="#00ff99"
        )

        view_expenses()

    else:

        status_label.config(
            text="Select an expense!",
            fg="red"
        )


# View Expenses
def view_expenses():

    total_expense = 0

    expenses_tree.delete(*expenses_tree.get_children())

    if os.path.exists("expenses.txt"):

        with open("expenses.txt", "r") as file:

            for line in file:

                date, category, amount = line.strip().split(",")

                expenses_tree.insert(
                    "",
                    tk.END,
                    values=(date, category, amount)
                )

                total_expense += float(amount)

    total_label.config(
        text=f"Total Expense: ₹{total_expense:.2f}"
    )


# Search Expense
def search_expense():

    search_text = search_entry.get().lower()

    expenses_tree.delete(*expenses_tree.get_children())

    with open("expenses.txt", "r") as file:

        for line in file:

            date, category, amount = line.strip().split(",")

            if search_text in category.lower():

                expenses_tree.insert(
                    "",
                    tk.END,
                    values=(date, category, amount)
                )


# ---------------- REPORT PAGE ---------------- #

def open_reports():

    report_window = tk.Toplevel()

    report_window.title("Reports")

    report_window.geometry("500x400")

    report_window.configure(bg="#2d3436")

    total = 0
    count = 0
    categories = {}

    if os.path.exists("expenses.txt"):

        with open("expenses.txt", "r") as file:

            for line in file:

                date, category, amount = line.strip().split(",")

                amount = float(amount)

                total += amount

                count += 1

                if category in categories:
                    categories[category] += amount
                else:
                    categories[category] = amount

    highest_category = "None"

    if categories:

        highest_category = max(
            categories,
            key=categories.get
        )

    title = tk.Label(
        report_window,
        text="EXPENSE REPORTS",
        bg="#2d3436",
        fg="#00cec9",
        font=("Arial", 22, "bold")
    )

    title.pack(pady=20)

    total_label_report = tk.Label(
        report_window,
        text=f"Total Expense: ₹{total:.2f}",
        bg="#2d3436",
        fg="white",
        font=("Arial", 14, "bold")
    )

    total_label_report.pack(pady=15)

    count_label = tk.Label(
        report_window,
        text=f"Number of Expenses: {count}",
        bg="#2d3436",
        fg="white",
        font=("Arial", 14, "bold")
    )

    count_label.pack(pady=15)

    highest_label = tk.Label(
        report_window,
        text=f"Highest Spending Category: {highest_category}",
        bg="#2d3436",
        fg="white",
        font=("Arial", 14, "bold")
    )

    highest_label.pack(pady=15)


# ---------------- ABOUT PAGE ---------------- #

def open_about():

    about_window = tk.Toplevel()

    about_window.title("About")

    about_window.geometry("500x350")

    about_window.configure(bg="#2d3436")

    title = tk.Label(
        about_window,
        text="ABOUT PROJECT",
        bg="#2d3436",
        fg="#00cec9",
        font=("Arial", 22, "bold")
    )

    title.pack(pady=20)

    about_text = """
Project Name:
Personal Finance Dashboard

Technologies Used:
Python, Tkinter, File Handling

Features:
• Login Authentication
• Add Expenses
• Delete Expenses
• Search Expenses
• Reports Page

Developed By:
Gowsika
"""

    content = tk.Label(
        about_window,
        text=about_text,
        bg="#2d3436",
        fg="white",
        justify="left",
        font=("Arial", 12)
    )

    content.pack(pady=20)


# ---------------- LOGIN WINDOW ---------------- #

login_window = tk.Tk()

login_window.title("Login")

login_window.geometry("400x300")

login_window.configure(bg="#1e272e")


# Login Function
def login():

    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "1234":

        login_window.destroy()

        open_dashboard()

    else:

        login_status.config(
            text="Invalid Username or Password",
            fg="red"
        )


# Login Title
login_title = tk.Label(
    login_window,
    text="LOGIN PAGE",
    bg="#1e272e",
    fg="#00cec9",
    font=("Arial", 22, "bold")
)

login_title.pack(pady=20)


# Username
username_label = tk.Label(
    login_window,
    text="Username",
    bg="#1e272e",
    fg="white",
    font=("Arial", 12, "bold")
)

username_label.pack()

username_entry = tk.Entry(
    login_window,
    width=25,
    font=("Arial", 11)
)

username_entry.pack(pady=10)


# Password
password_label = tk.Label(
    login_window,
    text="Password",
    bg="#1e272e",
    fg="white",
    font=("Arial", 12, "bold")
)

password_label.pack()

password_entry = tk.Entry(
    login_window,
    width=25,
    show="*",
    font=("Arial", 11)
)

password_entry.pack(pady=10)


# Login Button
login_button = tk.Button(
    login_window,
    text="Login",
    command=login,
    bg="#0984e3",
    fg="white",
    width=15,
    font=("Arial", 11, "bold")
)

login_button.pack(pady=20)


# Login Status
login_status = tk.Label(
    login_window,
    text="",
    bg="#1e272e",
    fg="white"
)

login_status.pack()


# ---------------- DASHBOARD WINDOW ---------------- #

def open_dashboard():

    global root
    global date_entry
    global category_var
    global amount_entry
    global expenses_tree
    global total_label
    global status_label
    global search_entry

    root = tk.Tk()

    root.title("Personal Finance Dashboard")

    root.geometry("1000x700")

    root.configure(bg="#1e272e")


    # Header
    header = tk.Label(
        root,
        text="PERSONAL FINANCE DASHBOARD",
        bg="#1e272e",
        fg="#00cec9",
        font=("Arial", 24, "bold")
    )

    header.pack(pady=20)


    # Form Frame
    form_frame = tk.Frame(root, bg="#1e272e")

    form_frame.pack(pady=10)


    # Date
    date_label = tk.Label(
        form_frame,
        text="Date:",
        bg="#1e272e",
        fg="white",
        font=("Arial", 12, "bold")
    )

    date_label.grid(row=0, column=0, padx=10, pady=10)

    date_entry = tk.Entry(
        form_frame,
        width=25,
        font=("Arial", 11)
    )

    date_entry.grid(row=0, column=1)


    # Category
    category_label = tk.Label(
        form_frame,
        text="Category:",
        bg="#1e272e",
        fg="white",
        font=("Arial", 12, "bold")
    )

    category_label.grid(row=1, column=0, padx=10, pady=10)

    category_var = tk.StringVar()

    category_dropdown = ttk.Combobox(
        form_frame,
        textvariable=category_var,
        values=[
            "Food",
            "Travel",
            "Shopping",
            "Bills",
            "Entertainment"
        ],
        width=22
    )

    category_dropdown.grid(row=1, column=1)


    # Amount
    amount_label = tk.Label(
        form_frame,
        text="Amount:",
        bg="#1e272e",
        fg="white",
        font=("Arial", 12, "bold")
    )

    amount_label.grid(row=2, column=0, padx=10, pady=10)

    amount_entry = tk.Entry(
        form_frame,
        width=25,
        font=("Arial", 11)
    )

    amount_entry.grid(row=2, column=1)


    # Add Button
    add_button = tk.Button(
        form_frame,
        text="Add Expense",
        command=add_expense,
        bg="#0984e3",
        fg="white",
        width=18,
        font=("Arial", 11, "bold")
    )

    add_button.grid(row=3, column=0, columnspan=2, pady=20)


    # Search Frame
    search_frame = tk.Frame(root, bg="#1e272e")

    search_frame.pack(pady=10)

    search_label = tk.Label(
        search_frame,
        text="Search Category:",
        bg="#1e272e",
        fg="white",
        font=("Arial", 11, "bold")
    )

    search_label.grid(row=0, column=0, padx=10)

    search_entry = tk.Entry(
        search_frame,
        width=25,
        font=("Arial", 11)
    )

    search_entry.grid(row=0, column=1, padx=10)

    search_button = tk.Button(
        search_frame,
        text="Search",
        command=search_expense,
        bg="#6c5ce7",
        fg="white",
        width=12,
        font=("Arial", 10, "bold")
    )

    search_button.grid(row=0, column=2, padx=10)


    # Table
    table_frame = tk.Frame(root)

    table_frame.pack(pady=20)

    columns = ("Date", "Category", "Amount")

    expenses_tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=10
    )

    expenses_tree.heading("Date", text="Date")
    expenses_tree.heading("Category", text="Category")
    expenses_tree.heading("Amount", text="Amount")

    expenses_tree.column("Date", width=250)
    expenses_tree.column("Category", width=250)
    expenses_tree.column("Amount", width=200)

    expenses_tree.pack()


    # Total Label
    total_label = tk.Label(
        root,
        text="",
        bg="#1e272e",
        fg="#00ff99",
        font=("Arial", 14, "bold")
    )

    total_label.pack(pady=10)


    # Status Label
    status_label = tk.Label(
        root,
        text="",
        bg="#1e272e",
        fg="white",
        font=("Arial", 11, "bold")
    )

    status_label.pack()


    # Button Frame
    button_frame = tk.Frame(root, bg="#1e272e")

    button_frame.pack(pady=20)


    # View Button
    view_button = tk.Button(
        button_frame,
        text="View Expenses",
        command=view_expenses,
        bg="#00b894",
        fg="white",
        width=18,
        font=("Arial", 10, "bold")
    )

    view_button.grid(row=0, column=0, padx=15)


    # Delete Button
    delete_button = tk.Button(
        button_frame,
        text="Delete Expense",
        command=delete_expense,
        bg="#d63031",
        fg="white",
        width=18,
        font=("Arial", 10, "bold")
    )

    delete_button.grid(row=0, column=1, padx=15)


    # Reports Button
    reports_button = tk.Button(
        button_frame,
        text="Reports",
        command=open_reports,
        bg="#fdcb6e",
        fg="black",
        width=18,
        font=("Arial", 10, "bold")
    )

    reports_button.grid(row=0, column=2, padx=15)


    # About Button
    about_button = tk.Button(
        button_frame,
        text="About",
        command=open_about,
        bg="#55efc4",
        fg="black",
        width=18,
        font=("Arial", 10, "bold")
    )

    about_button.grid(row=0, column=3, padx=15)


    # Create File
    if not os.path.exists("expenses.txt"):

        with open("expenses.txt", "w"):
            pass


    # Load Expenses
    view_expenses()

    root.mainloop()


login_window.mainloop()