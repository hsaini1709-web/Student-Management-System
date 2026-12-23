
import json
import os
import re
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STUDENTS_FILE = os.path.join(BASE_DIR, "students.json")
ACTIVITIES_FILE = os.path.join(BASE_DIR, "activities.json")


def load_data(file_path, data_name):
    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump([], file)
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            print(data_name + " file ka data sahi format mein nahi hai.")
            return []

        return data

    except json.JSONDecodeError:
        backup_path = file_path + ".corrupt"

        if not os.path.exists(backup_path):
            os.replace(file_path, backup_path)

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump([], file)

        print(data_name + " file corrupt thi. Purani file ka backup banaya gaya hai.")
        return []

    except OSError as error:
        print("File read karne mein problem:", error)
        return []


students = load_data(STUDENTS_FILE, "Students")
activities = load_data(ACTIVITIES_FILE, "Activities")


def save_data(file_path, data):
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
        return True

    except OSError as error:
        print("Data save nahi ho paya:", error)
        return False


def save_students():
    save_data(STUDENTS_FILE, students)


def save_activities():
    save_data(ACTIVITIES_FILE, activities)


next_student_id = max(
    [student["student_id"] for student in students],
    default=0
) + 1

next_activity_id = max(
    [activity["activity_id"] for activity in activities],
    default=0
) + 1


def get_positive_number(message):
    while True:
        value = input(message)

        if value.isdigit() and int(value) > 0:
            return int(value)

        print("Please enter a valid positive whole number.")


def find_student(student_id):
    for student in students:
        if student["student_id"] == student_id:
            return student

    return None


def find_activity(activity_id):
    for activity in activities:
        if activity["activity_id"] == activity_id:
            return activity

    return None


def get_valid_email():
    while True:
        email = input("Enter Student Email: ").strip()

        if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            return email

        print("Please enter a valid email address.")


def get_valid_date():
    while True:
        activity_date = input("Enter Activity Date (YYYY-MM-DD): ")

        try:
            datetime.strptime(activity_date, "%Y-%m-%d")
            return activity_date

        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD format.")


def add_student():
    global next_student_id

    print("\n--- Add Student ---")

    name = input("Enter Student Name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return

    age = get_positive_number("Enter Student Age: ")
    email = get_valid_email()

    student = {
        "student_id": next_student_id,
        "full_name": name,
        "age": age,
        "email": email,
        "status": "Active"
    }

    students.append(student)
    save_students()

    print("Student added successfully. Student ID:", next_student_id)
    next_student_id += 1


def view_all_students():
    print("\n--- All Active Students ---")

    active_students = [
        student for student in students
        if student["status"] == "Active"
    ]

    if not active_students:
        print("No active students found.")
        return

    for student in active_students:
        print(student)


def view_student_by_id():
    print("\n--- View Student ---")

    student_id = get_positive_number("Enter Student ID: ")
    student = find_student(student_id)

    if student:
        print(student)
    else:
        print("Student not found.")


def search_student():
    print("\n--- Search Student ---")

    student_id = get_positive_number("Enter Student ID to Search: ")
    student = find_student(student_id)

    if student:
        print("Student Found:")
        print(student)
    else:
        print("Student not found.")


def update_student():
    print("\n--- Update Student ---")

    student_id = get_positive_number("Enter Student ID: ")
    student = find_student(student_id)

    if not student:
        print("Student not found.")
        return

    name = input("Enter New Name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    age = get_positive_number("Enter New Age: ")
    email = get_valid_email()

    student["full_name"] = name
    student["age"] = age
    student["email"] = email

    save_students()
    print("Student updated successfully.")


def soft_delete_student():
    print("\n--- Deactivate Student ---")

    student_id = get_positive_number("Enter Student ID: ")
    student = find_student(student_id)

    if not student:
        print("Student not found.")
        return

    student["status"] = "Inactive"
    save_students()

    print("Student deactivated successfully.")


def restore_student():
    print("\n--- Restore Student ---")

    student_id = get_positive_number("Enter Student ID: ")
    student = find_student(student_id)

    if not student:
        print("Student not found.")
        return

    student["status"] = "Active"
    save_students()

    print("Student restored successfully.")


def hard_delete_student():
    print("\n--- Permanently Delete Student ---")

    student_id = get_positive_number("Enter Student ID: ")
    student = find_student(student_id)

    if not student:
        print("Student not found.")
        return

    students.remove(student)

    global activities
    activities = [
        activity for activity in activities
        if activity["student_id"] != student_id
    ]

    save_students()
    save_activities()

    print("Student and associated activities permanently deleted.")


def add_activity():
    global next_activity_id

    print("\n--- Add Activity ---")

    student_id = get_positive_number("Enter Student ID: ")
    student = find_student(student_id)

    if not student:
        print("Student not found.")
        return

    if student["status"] != "Active":
        print("Cannot add activity to an inactive student.")
        return

    activity_name = input("Enter Activity Name: ").strip()

    if not activity_name:
        print("Activity name cannot be empty.")
        return

    description = input("Enter Activity Description: ").strip()

    if not description:
        print("Description cannot be empty.")
        return

    activity_date = get_valid_date()

    activity = {
        "activity_id": next_activity_id,
        "student_id": student_id,
        "activity_name": activity_name,
        "description": description,
        "activity_date": activity_date
    }

    activities.append(activity)
    save_activities()

    print("Activity added successfully. Activity ID:", next_activity_id)
    next_activity_id += 1


def view_all_activities():
    print("\n--- All Activities ---")

    if not activities:
        print("No activities found.")
        return

    for activity in activities:
        print(activity)


def view_activities_by_student():
    print("\n--- Student Activities ---")

    student_id = get_positive_number("Enter Student ID: ")
    student = find_student(student_id)

    if not student:
        print("Student not found.")
        return

    student_activities = [
        activity for activity in activities
        if activity["student_id"] == student_id
    ]

    if not student_activities:
        print("No activities found for this student.")
        return

    for activity in student_activities:
        print(activity)


def update_activity():
    print("\n--- Update Activity ---")

    activity_id = get_positive_number("Enter Activity ID: ")
    activity = find_activity(activity_id)

    if not activity:
        print("Activity not found.")
        return

    activity_name = input("Enter New Activity Name: ").strip()

    if not activity_name:
        print("Activity name cannot be empty.")
        return

    description = input("Enter New Description: ").strip()

    if not description:
        print("Description cannot be empty.")
        return

    activity_date = get_valid_date()

    activity["activity_name"] = activity_name
    activity["description"] = description
    activity["activity_date"] = activity_date

    save_activities()
    print("Activity updated successfully.")


def delete_activity():
    print("\n--- Delete Activity ---")

    activity_id = get_positive_number("Enter Activity ID: ")
    activity = find_activity(activity_id)

    if not activity:
        print("Activity not found.")
        return

    activities.remove(activity)
    save_activities()

    print("Activity deleted successfully.")


def main():
    while True:
        print("\n================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. View Student by ID")
        print("4. Search Student by ID")
        print("5. Update Student")
        print("6. Deactivate Student")
        print("7. Restore Student")
        print("8. Permanently Delete Student")
        print("9. Add Activity")
        print("10. View All Activities")
        print("11. View Activities by Student")
        print("12. Update Activity")
        print("13. Delete Activity")
        print("0. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            view_student_by_id()
        elif choice == "4":
            search_student()
        elif choice == "5":
            update_student()
        elif choice == "6":
            soft_delete_student()
        elif choice == "7":
            restore_student()
        elif choice == "8":
            hard_delete_student()
        elif choice == "9":
            add_activity()
        elif choice == "10":
            view_all_activities()
        elif choice == "11":
            view_activities_by_student()
        elif choice == "12":
            update_activity()
        elif choice == "13":
            delete_activity()
        elif choice == "0":
            print("Thank you for using Student Management System.")
            break
        else:
            print("Invalid choice. Please try again.")


main()
