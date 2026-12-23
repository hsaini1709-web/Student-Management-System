
import re
from db_connection import create_connection


def validate_student(full_name, age, email):
    if not full_name or not full_name.strip():
        raise ValueError("Student name is required!")

    if isinstance(age, bool) or not str(age).isdigit() or int(age) <= 0:
        raise ValueError("Age must be a positive whole number!")

    if not email or not re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email.strip()):
        raise ValueError("Enter a valid email address!")

    return full_name.strip(), int(age), email.strip()


def add_student(full_name, age, email):
    try:
        full_name, age, email = validate_student(full_name, age, email)
    except ValueError as error:
        print("Validation Error:", error)
        return

    connection = create_connection()

    if connection:
        cursor = None
        try:
            cursor = connection.cursor()
            query = """
            INSERT INTO Students (full_name, age, email)
            VALUES (%s, %s, %s)
            """
            cursor.execute(query, (full_name, age, email))
            connection.commit()
            print("Student Added Successfully!")
            print("Student ID:", cursor.lastrowid)

        except Exception as error:
            connection.rollback()
            print("Database Error:", error)

        finally:
            if cursor:
                cursor.close()
            connection.close()


def view_all_students():
    connection = create_connection()

    if connection:
        cursor = None
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM Students")
            students = cursor.fetchall()

            if students:
                print("All Students:")
                for student in students:
                    print(student)
            else:
                print("No Students Found!")

        except Exception as error:
            print("Database Error:", error)

        finally:
            if cursor:
                cursor.close()
            connection.close()


def view_student_by_id(student_id):
    connection = create_connection()

    if connection:
        cursor = None
        try:
            cursor = connection.cursor()
            cursor.execute(
                "SELECT * FROM Students WHERE student_id = %s",
                (student_id,)
            )
            student = cursor.fetchone()

            if student:
                print("Student Found!")
                print(student)
            else:
                print("Student Not Found!")

        except Exception as error:
            print("Database Error:", error)

        finally:
            if cursor:
                cursor.close()
            connection.close()


def update_student(student_id, full_name, age, email):
    try:
        full_name, age, email = validate_student(full_name, age, email)
    except ValueError as error:
        print("Validation Error:", error)
        return

    connection = create_connection()

    if connection:
        cursor = None
        try:
            cursor = connection.cursor()
            query = """
            UPDATE Students
            SET full_name = %s, age = %s, email = %s
            WHERE student_id = %s
            """
            cursor.execute(query, (full_name, age, email, student_id))

            if cursor.rowcount > 0:
                connection.commit()
                print("Student Updated Successfully!")
            else:
                print("Student Not Found!")

        except Exception as error:
            connection.rollback()
            print("Database Error:", error)

        finally:
            if cursor:
                cursor.close()
            connection.close()


def update_student_status(student_id, status):
    if status not in ("Active", "Inactive"):
        print("Validation Error: Status must be Active or Inactive!")
        return

    connection = create_connection()

    if connection:
        cursor = None
        try:
            cursor = connection.cursor()
            cursor.execute(
                "UPDATE Students SET status = %s WHERE student_id = %s",
                (status, student_id)
            )

            if cursor.rowcount > 0:
                connection.commit()
                print("Student Status Updated Successfully!")
            else:
                print("Student Not Found!")

        except Exception as error:
            connection.rollback()
            print("Database Error:", error)

        finally:
            if cursor:
                cursor.close()
            connection.close()


def delete_student(student_id):
    connection = create_connection()

    if connection:
        cursor = None
        try:
            cursor = connection.cursor()
            cursor.execute(
                "DELETE FROM Students WHERE student_id = %s",
                (student_id,)
            )
            connection.commit()

            if cursor.rowcount > 0:
                print("Student Deleted Successfully!")
            else:
                print("Student Not Found!")

        except Exception as error:
            connection.rollback()
            print("Database Error:", error)

        finally:
            if cursor:
                cursor.close()
            connection.close()
