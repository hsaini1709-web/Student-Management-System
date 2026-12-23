
from datetime import datetime
from db_connection import create_connection


def validate_activity(student_id, activity_name, description, activity_date):
    if isinstance(student_id, bool) or not str(student_id).isdigit() or int(student_id) <= 0:
        raise ValueError("Student ID must be a positive whole number!")

    if not activity_name or not activity_name.strip():
        raise ValueError("Activity name is required!")

    if not description or not description.strip():
        raise ValueError("Activity description is required!")

    if not activity_date:
        raise ValueError("Activity date is required!")

    try:
        datetime.strptime(activity_date, "%Y-%m-%d")
    except (ValueError, TypeError):
        raise ValueError("Date must be in YYYY-MM-DD format!")

    return int(student_id), activity_name.strip(), description.strip()


def validate_id(record_id, field_name):
    if isinstance(record_id, bool) or not str(record_id).isdigit() or int(record_id) <= 0:
        raise ValueError(field_name + " must be a positive whole number!")

    return int(record_id)


def add_activity(student_id, activity_name, description, activity_date):
    try:
        student_id, activity_name, description = validate_activity(
            student_id, activity_name, description, activity_date
        )
    except ValueError as error:
        print("Validation Error:", error)
        return

    connection = create_connection()

    if connection:
        cursor = None
        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT student_id FROM Students WHERE student_id = %s",
                (student_id,)
            )

            if not cursor.fetchone():
                print("Student Not Found!")
                return

            query = """
            INSERT INTO Activities
            (student_id, activity_name, description, activity_date)
            VALUES (%s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (student_id, activity_name, description, activity_date)
            )

            connection.commit()
            print("Activity Added Successfully!")
            print("Activity ID:", cursor.lastrowid)

        except Exception as error:
            connection.rollback()
            print("Database Error:", error)

        finally:
            if cursor:
                cursor.close()
            connection.close()


def view_all_activities():
    connection = create_connection()

    if connection:
        cursor = None
        try:
            cursor = connection.cursor()

            query = """
            SELECT Activities.activity_id,
                   Students.full_name,
                   Activities.activity_name,
                   Activities.description,
                   Activities.activity_date
            FROM Activities
            INNER JOIN Students
            ON Activities.student_id = Students.student_id
            """

            cursor.execute(query)
            activities = cursor.fetchall()

            if activities:
                print("All Activities:")
                for activity in activities:
                    print(activity)
            else:
                print("No Activities Found!")

        except Exception as error:
            print("Database Error:", error)

        finally:
            if cursor:
                cursor.close()
            connection.close()


def view_activities_by_student(student_id):
    try:
        student_id = validate_id(student_id, "Student ID")
    except ValueError as error:
        print("Validation Error:", error)
        return

    connection = create_connection()

    if connection:
        cursor = None
        try:
            cursor = connection.cursor()

            query = """
            SELECT Activities.activity_id,
                   Students.full_name,
                   Activities.activity_name,
                   Activities.description,
                   Activities.activity_date
            FROM Activities
            JOIN Students
            ON Activities.student_id = Students.student_id
            WHERE Activities.student_id = %s
            """

            cursor.execute(query, (student_id,))
            activities = cursor.fetchall()

            if activities:
                print("Student Activities Found!")
                for activity in activities:
                    print(activity)
            else:
                print("No Activities Found!")

        except Exception as error:
            print("Database Error:", error)

        finally:
            if cursor:
                cursor.close()
            connection.close()


def view_activity_by_id(activity_id):
    try:
        activity_id = validate_id(activity_id, "Activity ID")
    except ValueError as error:
        print("Validation Error:", error)
        return

    connection = create_connection()

    if connection:
        cursor = None
        try:
            cursor = connection.cursor()

            query = """
            SELECT Activities.activity_id,
                   Students.full_name,
                   Activities.activity_name,
                   Activities.description,
                   Activities.activity_date
            FROM Activities
            JOIN Students
            ON Activities.student_id = Students.student_id
            WHERE Activities.activity_id = %s
            """

            cursor.execute(query, (activity_id,))
            activity = cursor.fetchone()

            if activity:
                print("Activity Found!")
                print(activity)
            else:
                print("Activity Not Found!")

        except Exception as error:
            print("Database Error:", error)

        finally:
            if cursor:
                cursor.close()
            connection.close()


def update_activity(activity_id, activity_name, description, activity_date):
    try:
        activity_id = validate_id(activity_id, "Activity ID")

        if not activity_name or not activity_name.strip():
            raise ValueError("Activity name is required!")

        if not description or not description.strip():
            raise ValueError("Activity description is required!")

        if not activity_date:
            raise ValueError("Activity date is required!")

        datetime.strptime(activity_date, "%Y-%m-%d")

    except (ValueError, TypeError) as error:
        print("Validation Error:", error)
        return

    connection = create_connection()

    if connection:
        cursor = None
        try:
            cursor = connection.cursor()

            query = """
            UPDATE Activities
            SET activity_name = %s,
                description = %s,
                activity_date = %s
            WHERE activity_id = %s
            """

            cursor.execute(
                query,
                (activity_name.strip(), description.strip(), activity_date, activity_id)
            )

            if cursor.rowcount > 0:
                connection.commit()
                print("Activity Updated Successfully!")
            else:
                print("Activity Not Found!")

        except Exception as error:
            connection.rollback()
            print("Database Error:", error)

        finally:
            if cursor:
                cursor.close()
            connection.close()


def delete_activity(activity_id):
    try:
        activity_id = validate_id(activity_id, "Activity ID")
    except ValueError as error:
        print("Validation Error:", error)
        return

    connection = create_connection()

    if connection:
        cursor = None
        try:
            cursor = connection.cursor()

            cursor.execute(
                "DELETE FROM Activities WHERE activity_id = %s",
                (activity_id,)
            )

            if cursor.rowcount > 0:
                connection.commit()
                print("Activity Deleted Successfully!")
            else:
                print("Activity Not Found!")

        except Exception as error:
            connection.rollback()
            print("Database Error:", error)

        finally:
            if cursor:
                cursor.close()
            connection.close()
