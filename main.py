from equipment import borrow_equipment_cli, return_equipment_cli, view_borrowed_cli
from head_count import (record_headcount_cli, view_headcount_cli,
                        avg_headcount_per_day_cli, avg_headcount_per_week_cli, plot_headcount_over_time_cli)
from staff_sign_in import sign_in_cli, sign_out_cli, view_shifts_cli, create_staff_account_cli
from database import get_connection, create_tables
from gui import main_gui



def main_menu():
    while True:
        print("\n=== Gym Management System ===")
        print("1. Equipment")
        print("2. Headcount")
        print("3. Staff Sign-In/Out")
        print("4. Exit System")
        print("\nPress 'q' at any point to go back")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            equipment_menu()
        elif choice == "2":
            headcount_menu()
        elif choice == "3":
            staff_menu()
        elif choice == "4":
            print("\nExiting system. Goodbye!")
            break
        elif choice == 'q':
            print("\nAlready at Main Menu")
        else:
            print("\nInvalid choice. Try again.")


# -------------------------------
# Equipment Menu
# -------------------------------
def equipment_menu():
    while True:
        print("\n--- Equipment Menu ---")
        print("1. Borrow Equipment")
        print("2. Return Equipment")
        print("3. View Borrowed Equipment")
        print("4. Back to Main Menu")
        choice = input("\nEnter your choice: ")

        if choice == "1":
            borrow_equipment_cli()
        elif choice == "2":
            return_equipment_cli()
        elif choice == "3":
            view_borrowed_cli()
        elif choice == "4":
            break
        elif choice == 'q':
            print("\nAlready at Menu")
        else:
            print("\nInvalid choice. Try again.")


# -------------------------------
# Headcount Menu
# -------------------------------
def headcount_menu():
    while True:
        print("\n--- Headcount Menu ---")
        print("1. Record Headcount")
        print("2. View Headcount History")
        print("3. Average Headcount per Day")
        print("4. Average Headcount per Week")
        print("5. Plot Headcount Over Time")
        print("6. Back to Main Menu")
        choice = input("\nEnter your choice: ")

        if choice == "1":
            record_headcount_cli()
        elif choice == "2":
            view_headcount_cli()
        elif choice == "3":
            avg_headcount_per_day_cli()
        elif choice == "4":
            avg_headcount_per_week_cli()
        elif choice == "5":
            plot_headcount_over_time_cli()
        elif choice == "6":
            break
        elif choice == 'q':
            print("\nAlready at Menu")
        else:
            print("\nInvalid choice. Try again.")


# -------------------------------
# Staff Menu
# -------------------------------
def staff_menu():
    while True:
        print("\n--- Staff Menu ---")
        print("1. Sign In")
        print("2. Sign Out")
        print("3. View Staff Shifts")
        print("4. Back to Main Menu")
        choice = input("\nEnter your choice: ")


        if choice in ["1", "2"]:
            staff_name = input("Enter your User_name: ")
            password = None

            if staff_name == 'q':
                staff_menu()
                break

            # Check if staff account exists
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM staff_accounts WHERE name = ?", (staff_name,))
            exists = cursor.fetchone()
            conn.close()

            if not exists:
                print(f"\nNo account found for '{staff_name}'.")
                create_choice = input("Do you want to create a new staff account? (y/n): ").lower()
                if create_choice == "y":
                    staff_name, password = create_staff_account_cli()
                elif create_choice == "n":
                    print("\nCannot proceed without an account.")
                    continue
                else:
                    print("\nInvalid input. Try again!")
                    continue

                # Re-check after attempted creation
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("SELECT name FROM staff_accounts WHERE name = ?", (staff_name,))
                exists = cursor.fetchone()
                conn.close()
                if not exists:
                    print("Account creation failed. Please try again.")
                    continue

            # Proceed to selected option
            if choice == "1":
                sign_in_cli(name_=staff_name, pass_=password)
            else:
                sign_out_cli(name_=staff_name, pass_=password)


        elif choice == "3":
            view_shifts_cli()
        elif choice == "4":
            break
        elif choice == 'q':
            print("\nAlready at Menu")
        else:
            print("\nInvalid choice. Try again.")


if __name__ == "__main__":
    create_tables()  # ensure tables exist

    while True:
        print("\n=== Gym Management System ===")
        print("Press 'm' for CLI")
        print("Press 'g' for GUI")
        print("Press 'q' to Quit")
        choice = input("\nEnter your choice: ").lower()

        if choice == 'm':
            main_menu()
            break
        elif choice == 'g':
            main_gui()
            break
        elif choice == 'q':
            print("\nProgram exited. Goodbye!")
            break
        else:
            print("\nInvalid choice. Try again!")
