from utils import (create_staff_account_logic, verify_password_logic, sign_in_logic,
                    sign_out_logic, view_shifts_logic)



def create_staff_account_cli():
    name = input("Enter staff User_name: ")
    if name == 'q':
        return
    while True:
        password = input("Enter password: ")

        if password == 'q':
            return
        if len(password) >= 6:
            break
        print("\nYour password needs to be at least 6 characters long!")

    result = create_staff_account_logic(name, password)
    print(result)
    return name, password


def sign_in_cli(name_, pass_):
    if not name_:
        name = input("Enter staff User_name: ")
        if name == 'q':
            return
    else:
        name = name_

    if not pass_:
        password = input("Enter password: ")
        if password == 'q':
            return
    else:
        password = pass_

    verified, msg = verify_password_logic(name, password)
    if not verified:
        print(msg)
        return
    result = sign_in_logic(name)
    print(result)


def sign_out_cli(name_, pass_):
    if not name_:
        name = input("Enter staff User_name: ")
        if name == 'q':
            return
    else:
        name = name_

    if not pass_:
        password = input("Enter password: ")
        if password == 'q':
            return
    else:
        password = pass_

    success, msg = sign_out_logic(name, password)
    print(msg)


def view_shifts_cli():
    shifts = view_shifts_logic()
    print("\n--- Staff Sign-In History ---")
    for shift in shifts:
        print(f"{shift['name']} | Date: {shift['date']} | Start: {shift['start']} | "
              f"End: {shift['end']} | Hours: {shift['hours']}")
    print("-----------------------------\n")

