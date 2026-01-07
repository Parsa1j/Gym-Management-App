import sqlite3
from datetime import datetime
from database import get_connection
import hashlib



def borrow_equipment_logic(student_id, student_name, equipment_name):
    conn = get_connection()
    cursor = conn.cursor()

    # Check if equipment is already borrowed today by this student
    cursor.execute("""
        SELECT * FROM equipment
        WHERE student_id = ? AND equipment = ? AND return_time IS NULL
    """, (student_id, equipment_name))

    if cursor.fetchone():
        message = f"Sorry, '{equipment_name}' is already borrowed by this student and not yet returned."
    else:
        # Insert borrow record
        cursor.execute("""
            INSERT INTO equipment (student_id, name, equipment, borrowed_time)
            VALUES (?, ?, ?, ?)
        """, (student_id, student_name, equipment_name, datetime.now().strftime("%H:%M")))
        message = f"'{equipment_name}' borrowed successfully by {student_name}!"

    conn.commit()
    conn.close()
    return message


def return_equipment_logic(student_id, equipment_name):
    conn = get_connection()
    cursor = conn.cursor()

    # Find borrowed record that hasn't been returned yet
    cursor.execute("""
        SELECT record_id FROM equipment
        WHERE student_id = ? AND equipment = ? AND return_time IS NULL
        ORDER BY record_id DESC LIMIT 1
    """, (student_id, equipment_name))

    borrow = cursor.fetchone()
    if borrow:
        record_id = borrow[0]
        cursor.execute("""
            UPDATE equipment
            SET return_time = ?
            WHERE record_id = ?
        """, (datetime.now().strftime("%H:%M"), record_id))
        conn.commit()
        conn.close()
        return f"'{equipment_name}' returned successfully!"
    else:
        conn.close()
        return "No borrowed record found for this student and equipment."


def view_borrowed_logic():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT record_id, student_id, name, equipment, date, borrowed_time, return_time
        FROM equipment
        ORDER BY date DESC, borrowed_time DESC
    """)
    rows = cursor.fetchall()

    conn.close()
    return rows

def record_headcount_logic(count):
    if count < 0:
        return "Headcount cannot be negative."

    conn = get_connection()
    cursor = conn.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    cursor.execute(
        "INSERT INTO headcount (timestamp, count) VALUES (?, ?)",
        (timestamp, count)
    )
    conn.commit()
    conn.close()

    return f"Headcount of {count} recorded at {timestamp}"

def view_headcount_logic():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT record_id, timestamp, count FROM headcount ORDER BY timestamp DESC"
    )
    rows = cursor.fetchall()
    conn.close()
    return rows

def avg_headcount_per_day_logic():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT DATE(timestamp), AVG(count)
        FROM headcount
        GROUP BY DATE(timestamp)
        ORDER BY DATE(timestamp)
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows

def avg_headcount_per_week_logic():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT STRFTIME('%Y-%W', timestamp), AVG(count)
        FROM headcount
        GROUP BY STRFTIME('%Y-%W', timestamp)
        ORDER BY STRFTIME('%Y-%W', timestamp)
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows

def plot_headcount_over_time_logic():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT timestamp, count
        FROM headcount
        ORDER BY timestamp
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def create_staff_account_logic(name, password):
    password_hash = hash_password(password)
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO staff_accounts (name, password) VALUES (?, ?)",
            (name, password_hash)
        )
        conn.commit()
        return f"Staff account for '{name}' created successfully."
    except sqlite3.IntegrityError:
        return "\nAccount already exists!"
    finally:
        conn.close()

def verify_password_logic(name, password):
    password_hash = hash_password(password)
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM staff_accounts WHERE name = ?", (name,))
    result = cursor.fetchone()
    conn.close()
    if not result:
        return False, "Staff account not found!"
    if result[0] == password_hash:
        return True, "Password verified."
    else:
        return False, "\nIncorrect password!"

def sign_in_logic(staff_name):
    conn = get_connection()
    cursor = conn.cursor()

    # Check if staff has already signed in today
    cursor.execute("""
        SELECT * FROM staff_sign_in
        WHERE name = ? AND date = ? AND end_time = ''
    """, (staff_name, datetime.now().strftime("%Y-%m-%d")))
    if cursor.fetchone():
        conn.close()
        return "Already signed in today. Please sign out first."

    cursor.execute("""
        INSERT INTO staff_sign_in (name, date, start_time, end_time, hours)
        VALUES (?, ?, ?, ?, ?)
    """, (
        staff_name,
        datetime.now().strftime("%Y-%m-%d"),
        datetime.now().strftime("%H:%M"),
        "",  # end_time empty until sign-out
        0.0
    ))
    conn.commit()
    conn.close()
    return f"{staff_name} signed in at {datetime.now().strftime('%H:%M')}"

def sign_out_logic(staff_name, password):
    # Verify password first
    verified, msg = verify_password_logic(staff_name, password)
    if not verified:
        return False, msg

    conn = get_connection()
    cursor = conn.cursor()

    # Find latest record for today with empty end_time
    cursor.execute("""
        SELECT rowid, start_time FROM staff_sign_in
        WHERE name = ? AND date = ? AND end_time = ''
        ORDER BY rowid DESC LIMIT 1
    """, (staff_name, datetime.now().strftime("%Y-%m-%d")))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return False, "No active sign-in record found for today."

    rowid, start_time_str = row
    start_time = datetime.strptime(start_time_str, "%H:%M")
    end_time = datetime.now()
    hours_worked = (end_time - start_time).seconds / 3600  # convert to hours

    cursor.execute("""
        UPDATE staff_sign_in
        SET end_time = ?, hours = ?
        WHERE rowid = ?
    """, (end_time.strftime("%H:%M"), round(hours_worked, 2), rowid))

    conn.commit()
    conn.close()
    return True, f"{staff_name} signed out at {end_time.strftime('%H:%M')} (Hours worked: {round(hours_worked, 2)})"


def view_shifts_logic():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT name, date, start_time, end_time, hours
        FROM staff_sign_in
        ORDER BY date DESC, start_time DESC
    """)
    rows = cursor.fetchall()
    conn.close()

    # Return data as a list of dictionaries for flexibility
    shifts = []
    for row in rows:
        name, date, start, end, hours = row
        end_display = end if end else "Still working"
        shifts.append({
            "name": name,
            "date": date,
            "start": start,
            "end": end_display,
            "hours": hours
        })
    return shifts

