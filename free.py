import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from utils import (
    borrow_equipment_logic, return_equipment_logic, view_borrowed_logic,
    record_headcount_logic, view_headcount_logic, avg_headcount_per_day_logic,
    avg_headcount_per_week_logic, plot_headcount_over_time_logic,
    create_staff_account_logic, verify_password_logic, sign_in_logic,
    sign_out_logic, view_shifts_logic
)


class GymGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Gym Management System")
        self.root.geometry("1200x800")

        # Use a modern theme from ttkbootstrap
        self.style = ttk.Style(theme="darkly")

        # Configure custom styles
        self.style.configure("Success.TLabel", foreground="#28a745")
        self.style.configure("Danger.TLabel", foreground="#dc3545")
        self.style.configure("Header.TLabel", font=("Arial", 14, "bold"))

        # Create main frame with padding
        main_frame = ttk.Frame(root, padding=10)
        main_frame.pack(fill=BOTH, expand=YES)

        # Status bar - Create this FIRST
        self.status_var = tk.StringVar()
        self.status_var.set("Ready - Gym Management System v1.0")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var,
                               bootstyle=SECONDARY, relief=SUNKEN, anchor=W)
        status_bar.pack(side=BOTTOM, fill=X, pady=(10, 0))

        # Header with logo and title
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=X, pady=(0, 20))

        ttk.Label(header_frame, text="🏋️", font=("Arial", 24)).pack(side=LEFT, padx=(0, 10))
        ttk.Label(header_frame, text="Gym Management System",
                  font=("Arial", 20, "bold"), bootstyle=PRIMARY).pack(side=LEFT)

        # Create main notebook (tabbed interface)
        self.notebook = ttk.Notebook(main_frame, bootstyle=PRIMARY)
        self.notebook.pack(fill=BOTH, expand=YES)

        # Create frames for each section
        self.equipment_frame = ttk.Frame(self.notebook, padding=15)
        self.headcount_frame = ttk.Frame(self.notebook, padding=15)
        self.staff_frame = ttk.Frame(self.notebook, padding=15)

        self.notebook.add(self.equipment_frame, text="🏋️ Equipment Management")
        self.notebook.add(self.headcount_frame, text="👥 Headcount Tracking")
        self.notebook.add(self.staff_frame, text="👨‍💼 Staff Management")

        # Initialize each section
        self.setup_equipment_section()
        self.setup_headcount_section()
        self.setup_staff_section()

    def setup_equipment_section(self):
        # Main container with grid layout
        main_container = ttk.Frame(self.equipment_frame)
        main_container.pack(fill=BOTH, expand=YES)

        # Left side - Input forms
        left_frame = ttk.Frame(main_container)
        left_frame.grid(row=0, column=0, padx=10, pady=10, sticky=NSEW)

        # Equipment Borrow Section
        borrow_frame = ttk.Labelframe(left_frame, text="📥 Borrow Equipment", padding=15, bootstyle=INFO)
        borrow_frame.pack(fill=X, pady=(0, 15))

        ttk.Label(borrow_frame, text="Student ID:").grid(row=0, column=0, padx=5, pady=5, sticky=E)
        self.student_id_entry = ttk.Entry(borrow_frame, width=25)
        self.student_id_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(borrow_frame, text="Student Name:").grid(row=1, column=0, padx=5, pady=5, sticky=E)
        self.student_name_entry = ttk.Entry(borrow_frame, width=25)
        self.student_name_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(borrow_frame, text="Equipment:").grid(row=2, column=0, padx=5, pady=5, sticky=E)
        self.equipment_entry = ttk.Entry(borrow_frame, width=25)
        self.equipment_entry.grid(row=2, column=1, padx=5, pady=5)

        ttk.Button(borrow_frame, text="Borrow Equipment", command=self.borrow_equipment_gui,
                   bootstyle=SUCCESS, width=20).grid(row=3, column=0, columnspan=2, pady=10)

        # Equipment Return Section
        return_frame = ttk.Labelframe(left_frame, text="📤 Return Equipment", padding=15, bootstyle=WARNING)
        return_frame.pack(fill=X, pady=(0, 15))

        ttk.Label(return_frame, text="Student ID:").grid(row=0, column=0, padx=5, pady=5, sticky=E)
        self.return_id_entry = ttk.Entry(return_frame, width=25)
        self.return_id_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(return_frame, text="Equipment:").grid(row=1, column=0, padx=5, pady=5, sticky=E)
        self.return_equipment_entry = ttk.Entry(return_frame, width=25)
        self.return_equipment_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Button(return_frame, text="Return Equipment", command=self.return_equipment_gui,
                   bootstyle=DANGER, width=20).grid(row=2, column=0, columnspan=2, pady=10)

        # Right side - Equipment list
        right_frame = ttk.Frame(main_container)
        right_frame.grid(row=0, column=1, padx=10, pady=10, sticky=NSEW)

        # View Borrowed Equipment Section
        view_frame = ttk.Labelframe(right_frame, text="📋 Borrowed Equipment", padding=15, bootstyle=PRIMARY)
        view_frame.pack(fill=BOTH, expand=YES)

        # Create a treeview to display borrowed equipment with colored rows
        columns = ("ID", "Student ID", "Name", "Equipment", "Date", "Borrowed", "Returned", "Status")
        self.equipment_tree = ttk.Treeview(view_frame, columns=columns, show="headings", height=15)

        # Configure columns
        column_widths = [50, 100, 120, 120, 100, 80, 80, 80]
        for i, col in enumerate(columns):
            self.equipment_tree.heading(col, text=col)
            self.equipment_tree.column(col, width=column_widths[i], anchor=CENTER)

        # Add scrollbar
        scrollbar = ttk.Scrollbar(view_frame, orient=VERTICAL, bootstyle=ROUND, command=self.equipment_tree.yview)
        scrollbar.pack(side=RIGHT, fill=Y)
        self.equipment_tree.configure(yscrollcommand=scrollbar.set)
        self.equipment_tree.pack(fill=BOTH, expand=YES)

        ttk.Button(view_frame, text="🔄 Refresh List", command=self.view_borrowed_gui,
                   bootstyle=INFO, width=15).pack(pady=10)

        # Configure grid weights for resizing
        main_container.columnconfigure(0, weight=1)
        main_container.columnconfigure(1, weight=2)
        main_container.rowconfigure(0, weight=1)
        right_frame.rowconfigure(0, weight=1)
        right_frame.columnconfigure(0, weight=1)
        view_frame.rowconfigure(0, weight=1)
        view_frame.columnconfigure(0, weight=1)

        # Load initial data
        self.view_borrowed_gui()

    def setup_headcount_section(self):
        # Main container with grid layout
        main_container = ttk.Frame(self.headcount_frame)
        main_container.pack(fill=BOTH, expand=YES)

        # Left side - Input forms
        left_frame = ttk.Frame(main_container)
        left_frame.grid(row=0, column=0, padx=10, pady=10, sticky=NSEW)

        # Record Headcount Section
        record_frame = ttk.Labelframe(left_frame, text="📊 Record Headcount", padding=15, bootstyle=INFO)
        record_frame.pack(fill=X, pady=(0, 15))

        ttk.Label(record_frame, text="Current Count:").grid(row=0, column=0, padx=5, pady=5, sticky=E)
        self.headcount_entry = ttk.Entry(record_frame, width=15)
        self.headcount_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Button(record_frame, text="Record Headcount", command=self.record_headcount_gui,
                   bootstyle=SUCCESS, width=15).grid(row=0, column=2, padx=5, pady=5)

        # Analytics Section
        analytics_frame = ttk.Labelframe(left_frame, text="📈 Analytics", padding=15, bootstyle=WARNING)
        analytics_frame.pack(fill=X, pady=(0, 15))

        ttk.Button(analytics_frame, text="Daily Averages", command=self.avg_headcount_per_day_gui,
                   bootstyle=INFO, width=15).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(analytics_frame, text="Weekly Averages", command=self.avg_headcount_per_week_gui,
                   bootstyle=INFO, width=15).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(analytics_frame, text="Plot Headcount", command=self.plot_headcount_over_time_gui,
                   bootstyle=INFO, width=15).grid(row=0, column=2, padx=5, pady=5)

        # Right side - Headcount list
        right_frame = ttk.Frame(main_container)
        right_frame.grid(row=0, column=1, padx=10, pady=10, sticky=NSEW)

        # Headcount History Section
        history_frame = ttk.Labelframe(right_frame, text="📋 Headcount History", padding=15, bootstyle=PRIMARY)
        history_frame.pack(fill=BOTH, expand=YES)

        # Create a treeview to display headcount history
        columns = ("ID", "Timestamp", "Count")
        self.headcount_tree = ttk.Treeview(history_frame, columns=columns, show="headings", height=15)

        # Configure columns
        column_widths = [50, 150, 80]
        for i, col in enumerate(columns):
            self.headcount_tree.heading(col, text=col)
            self.headcount_tree.column(col, width=column_widths[i], anchor=CENTER)

        # Add scrollbar
        scrollbar = ttk.Scrollbar(history_frame, orient=VERTICAL, bootstyle=ROUND, command=self.headcount_tree.yview)
        scrollbar.pack(side=RIGHT, fill=Y)
        self.headcount_tree.configure(yscrollcommand=scrollbar.set)
        self.headcount_tree.pack(fill=BOTH, expand=YES)

        ttk.Button(history_frame, text="🔄 Refresh List", command=self.view_headcount_gui,
                   bootstyle=INFO, width=15).pack(pady=10)

        # Configure grid weights for resizing
        main_container.columnconfigure(0, weight=1)
        main_container.columnconfigure(1, weight=2)
        main_container.rowconfigure(0, weight=1)
        right_frame.rowconfigure(0, weight=1)
        right_frame.columnconfigure(0, weight=1)
        history_frame.rowconfigure(0, weight=1)
        history_frame.columnconfigure(0, weight=1)

        # Load initial data
        self.view_headcount_gui()

    def setup_staff_section(self):
        # Main container with grid layout
        main_container = ttk.Frame(self.staff_frame)
        main_container.pack(fill=BOTH, expand=YES)

        # Left side - Input forms
        left_frame = ttk.Frame(main_container)
        left_frame.grid(row=0, column=0, padx=10, pady=10, sticky=NSEW)

        # Staff Authentication Section
        auth_frame = ttk.Labelframe(left_frame, text="🔐 Staff Authentication", padding=15, bootstyle=INFO)
        auth_frame.pack(fill=X, pady=(0, 15))

        ttk.Label(auth_frame, text="Username:").grid(row=0, column=0, padx=5, pady=5, sticky=E)
        self.username_entry = ttk.Entry(auth_frame, width=20)
        self.username_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(auth_frame, text="Password:").grid(row=1, column=0, padx=5, pady=5, sticky=E)
        self.password_entry = ttk.Entry(auth_frame, width=20, show="*")
        self.password_entry.grid(row=1, column=1, padx=5, pady=5)

        button_frame = ttk.Frame(auth_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=10)

        ttk.Button(button_frame, text="Sign In", command=self.sign_in_gui,
                   bootstyle=SUCCESS, width=10).grid(row=0, column=0, padx=5)
        ttk.Button(button_frame, text="Sign Out", command=self.sign_out_gui,
                   bootstyle=DANGER, width=10).grid(row=0, column=1, padx=5)
        ttk.Button(button_frame, text="Create Account", command=self.create_staff_account_gui,
                   bootstyle=INFO, width=12).grid(row=0, column=2, padx=5)

        # Right side - Staff shifts list
        right_frame = ttk.Frame(main_container)
        right_frame.grid(row=0, column=1, padx=10, pady=10, sticky=NSEW)

        # Staff Shifts Section
        shifts_frame = ttk.Labelframe(right_frame, text="📋 Staff Shifts", padding=15, bootstyle=PRIMARY)
        shifts_frame.pack(fill=BOTH, expand=YES)

        # Create a treeview to display staff shifts
        columns = ("Name", "Date", "Start Time", "End Time", "Hours")
        self.shifts_tree = ttk.Treeview(shifts_frame, columns=columns, show="headings", height=15)

        # Configure columns
        column_widths = [100, 100, 100, 100, 80]
        for i, col in enumerate(columns):
            self.shifts_tree.heading(col, text=col)
            self.shifts_tree.column(col, width=column_widths[i], anchor=CENTER)

        # Add scrollbar
        scrollbar = ttk.Scrollbar(shifts_frame, orient=VERTICAL, bootstyle=ROUND, command=self.shifts_tree.yview)
        scrollbar.pack(side=RIGHT, fill=Y)
        self.shifts_tree.configure(yscrollcommand=scrollbar.set)
        self.shifts_tree.pack(fill=BOTH, expand=YES)

        ttk.Button(shifts_frame, text="🔄 Refresh List", command=self.view_shifts_gui,
                   bootstyle=INFO, width=15).pack(pady=10)

        # Configure grid weights for resizing
        main_container.columnconfigure(0, weight=1)
        main_container.columnconfigure(1, weight=2)
        main_container.rowconfigure(0, weight=1)
        right_frame.rowconfigure(0, weight=1)
        right_frame.columnconfigure(0, weight=1)
        shifts_frame.rowconfigure(0, weight=1)
        shifts_frame.columnconfigure(0, weight=1)

        # Load initial data
        self.view_shifts_gui()

    def view_borrowed_gui(self):
        # Clear existing data
        for item in self.equipment_tree.get_children():
            self.equipment_tree.delete(item)

        # Get data from logic function
        rows = view_borrowed_logic()

        # Add data to treeview with color coding - INSERT AT POSITION 0 (TOP) INSTEAD OF END
        for row in rows:
            record_id, student_id, name, equipment, date, borrowed_time, return_time = row
            status = "Returned" if return_time else "Borrowed"

            # Insert the row at position 0 (top) instead of end
            item = self.equipment_tree.insert("", 0, values=(
                record_id, student_id, name, equipment, date,
                borrowed_time, return_time or "Not returned", status
            ))

            # Color code based on status
            if status == "Returned":
                self.equipment_tree.item(item, tags=('returned',))
            else:
                self.equipment_tree.item(item, tags=('borrowed',))

        # Configure tags for colors - DARKER VERSION
        self.equipment_tree.tag_configure('returned', background='#28a745',
                                          foreground='white')  # Dark green with white text
        self.equipment_tree.tag_configure('borrowed', background='#dc3545',
                                          foreground='white')  # Dark red with white text

        self.status_var.set("Borrowed equipment list refreshed")

    # Equipment GUI Functions
    def borrow_equipment_gui(self):
        student_id = self.student_id_entry.get()
        student_name = self.student_name_entry.get()
        equipment_name = self.equipment_entry.get()

        if not student_id or not student_name or not equipment_name:
            messagebox.showerror("Error", "All fields are required!")
            return

        if len(student_id) != 10:
            messagebox.showerror("Error", "Student ID must be 10 characters long!")
            return

        result = borrow_equipment_logic(student_id, student_name, equipment_name)
        self.status_var.set(f"Borrowed: {equipment_name} by {student_name}")

        # Clear fields and refresh view
        self.student_id_entry.delete(0, tk.END)
        self.student_name_entry.delete(0, tk.END)
        self.equipment_entry.delete(0, tk.END)
        self.view_borrowed_gui()

    def return_equipment_gui(self):
        student_id = self.return_id_entry.get()
        equipment_name = self.return_equipment_entry.get()

        if not student_id or not equipment_name:
            messagebox.showerror("Error", "Both fields are required!")
            return

        result = return_equipment_logic(student_id, equipment_name)
        self.status_var.set(f"Returned: {equipment_name} by {student_id}")

        # Clear fields and refresh view
        self.return_id_entry.delete(0, tk.END)
        self.return_equipment_entry.delete(0, tk.END)
        self.view_borrowed_gui()

    # Headcount GUI Functions
    def record_headcount_gui(self):
        count_str = self.headcount_entry.get()

        if not count_str:
            messagebox.showerror("Error", "Please enter a headcount!")
            return

        try:
            count = int(count_str)
            if count < 0:
                messagebox.showerror("Error", "Headcount cannot be negative!")
                return
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!")
            return

        result = record_headcount_logic(count)
        self.status_var.set(f"Recorded headcount: {count}")

        # Clear field and refresh view
        self.headcount_entry.delete(0, tk.END)
        self.view_headcount_gui()

    def view_headcount_gui(self):
        # Clear existing data
        for item in self.headcount_tree.get_children():
            self.headcount_tree.delete(item)

        # Get data from logic function
        rows = view_headcount_logic()

        # Add data to treeview with color coding based on headcount level
        for row in rows:
            record_id, timestamp, count = row

            # Insert the row at position 0 (top)
            item = self.headcount_tree.insert("", "end", values=(
                record_id, timestamp, count
            ))

            # Color coding with navy blue for optimal range
            if count <= 10:
                self.headcount_tree.item(item, tags=('empty',))  # Gray - Empty
            elif count <= 40:
                self.headcount_tree.item(item, tags=('very_quiet',))  # Light blue - Very quiet
            elif count <= 70:
                self.headcount_tree.item(item, tags=('optimal',))  # Navy blue - Optimal capacity
            elif count <= 100:
                self.headcount_tree.item(item, tags=('busy',))  # Orange - Busy
            else:
                self.headcount_tree.item(item, tags=('very_busy',))  # Red - Very busy

        # Configure tags for colors
        self.headcount_tree.tag_configure('empty', background='#f8f9fa', foreground='#6c757d')  # Light gray
        self.headcount_tree.tag_configure('very_quiet', background='#d1ecf1', foreground='#0c5460')  # Light blue
        self.headcount_tree.tag_configure('optimal', background='#2c3e50',
                                          foreground='white')  # Navy blue with white text
        self.headcount_tree.tag_configure('busy', background='#fd7e14', foreground='white')  # Orange with white text
        self.headcount_tree.tag_configure('very_busy', background='#dc3545', foreground='white')  # Red with white text

        self.status_var.set("Headcount history refreshed")

    def avg_headcount_per_day_gui(self):
        rows = avg_headcount_per_day_logic()

        if not rows:
            messagebox.showinfo("Info", "No headcount data available!")
            return

        # Create a new window to display results
        result_window = ttk.Toplevel(self.root)
        result_window.title("Daily Average Headcount")
        result_window.geometry("400x300")

        # Create a treeview to display results
        columns = ("Date", "Average Count")
        tree = ttk.Treeview(result_window, columns=columns, show="headings")

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)

        tree.pack(fill="both", expand=True, padx=10, pady=10)

        # Add data to treeview
        for day, avg_count in rows:
            tree.insert("", "end", values=(day, f"{avg_count:.2f}"))

        self.status_var.set("Displayed daily average headcount")

    def avg_headcount_per_week_gui(self):
        rows = avg_headcount_per_week_logic()

        if not rows:
            messagebox.showinfo("Info", "No headcount data available!")
            return

        # Create a new window to display results
        result_window = ttk.Toplevel(self.root)
        result_window.title("Weekly Average Headcount")
        result_window.geometry("400x300")

        # Create a treeview to display results
        columns = ("Week", "Average Count")
        tree = ttk.Treeview(result_window, columns=columns, show="headings")

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)

        tree.pack(fill="both", expand=True, padx=10, pady=10)

        # Add data to treeview
        for week, avg_count in rows:
            tree.insert("", "end", values=(f"Week {week}", f"{avg_count:.2f}"))

        self.status_var.set("Displayed weekly average headcount")

    def plot_headcount_over_time_gui(self):
        rows = plot_headcount_over_time_logic()

        if not rows:
            messagebox.showinfo("Info", "No headcount data available!")
            return

        # Create a new window for the plot
        plot_window = ttk.Toplevel(self.root)
        plot_window.title("Headcount Over Time")
        plot_window.geometry("800x600")

        # Extract data for plotting
        timestamps = [row[0] for row in rows]
        counts = [row[1] for row in rows]

        # Create matplotlib figure
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(timestamps, counts, marker="o", linestyle="-", color="#3498db")
        ax.set_xlabel("Time")
        ax.set_ylabel("Headcount")
        ax.set_title("Gym Headcount Over Time")
        plt.xticks(rotation=45)
        plt.tight_layout()

        # Embed the plot in the Tkinter window
        canvas = FigureCanvasTkAgg(fig, master=plot_window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        self.status_var.set("Displayed headcount plot")

    # Staff GUI Functions
    def create_staff_account_gui(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror("Error", "Username and password are required!")
            return

        if len(password) < 6:
            messagebox.showerror("Error", "Your password needs to be at least 6 characters long!")
            return

        result = create_staff_account_logic(username, password)
        messagebox.showinfo("Result", result)
        self.status_var.set(f"Created account for {username}")

        # Clear fields
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)

    def sign_in_gui(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror("Error", "Username and password are required!")
            return

        # Verify password first
        verified, msg = verify_password_logic(username, password)
        if not verified:
            messagebox.showerror("Error", msg)
            return

        result = sign_in_logic(username)
        self.status_var.set(f"{username} signed in")

        # Clear fields and refresh shifts
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.view_shifts_gui()

    def sign_out_gui(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror("Error", "Username and password are required!")
            return

        success, msg = sign_out_logic(username, password)
        if success:
            self.status_var.set(f"{username} signed out")
        else:
            messagebox.showerror("Error", msg)
            self.status_var.set(f"Sign out failed for {username}")

        # Clear fields and refresh shifts
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.view_shifts_gui()

    def view_shifts_gui(self):
        # Clear existing data
        for item in self.shifts_tree.get_children():
            self.shifts_tree.delete(item)

        # Get data from logic function
        shifts = view_shifts_logic()

        # Add data to treeview with color coding - INSERT AT POSITION 0
        for shift in shifts:
            name, date, start_time, end_time, hours = shift["name"], shift["date"], shift["start"], shift["end"], shift[
                "hours"]

            # Insert the row at position 0 (top)
            item = self.shifts_tree.insert("", 0, values=(
                name, date, start_time, end_time, hours
            ))

            # Color code based on status (working or signed out)
            if end_time == "Still working" or end_time == "" or end_time is None:
                self.shifts_tree.item(item, tags=('working',))
            else:
                self.shifts_tree.item(item, tags=('signed_out',))

        # Configure tags for colors
        self.shifts_tree.tag_configure('working', background='#2c3e50', foreground='white')  # Navy blue with white text
        self.shifts_tree.tag_configure('signed_out', background='#6c757d', foreground='white')  # Gray with white text

        self.status_var.set("Staff shifts list refreshed")


def main_gui():
    root = ttk.Window(themename="darkly")
    app = GymGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main_gui()