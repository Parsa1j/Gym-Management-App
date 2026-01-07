from utils import borrow_equipment_logic, return_equipment_logic, view_borrowed_logic


def borrow_equipment_cli():
    while True:
        student_id = input("Enter student ID: ")
        if student_id == 'q':
            return
        if len(student_id) == 10:
            break
        print("\nInvalid student ID, try again!")

    student_name = input("Enter student name: ")
    if student_name == 'q':
        return
    equipment_name = input("Enter equipment name: ")
    if equipment_name == 'q':
        return

    # Call logic
    result = borrow_equipment_logic(student_id, student_name, equipment_name)
    print(result)


def return_equipment_cli():
    student_id = input("Enter student ID: ")
    if student_id == 'q':
        return
    equipment_name = input("Enter equipment name: ")
    if equipment_name == 'q':
        return

    result = return_equipment_logic(student_id, equipment_name)
    print(result)


def view_borrowed_cli():
    rows = view_borrowed_logic()

    print("\n--- Borrowed Equipment ---")
    for row in rows:
        record_id, student_id, name, equipment_name, date, borrowed_time, return_time = row
        status = "Returned" if return_time else f"Borrowed at {borrowed_time}"
        print(f"{date} | {equipment_name} | Student: {name} ID: {student_id} | Status: {status}")
    print("--------------------------\n")

