from db_connection import create_connection

connection = create_connection()

if connection:
    cursor = None

    try:
        cursor = connection.cursor()

        connection.start_transaction()

        student_query = """
            INSERT INTO Students (full_name, age, email)
            VALUES (%s, %s, %s)
        """

        cursor.execute(
            student_query,
            ("Transaction Student", 21, "transaction2@gmail.com")
        )

        student_id = cursor.lastrowid

        activity_query = """
            INSERT INTO Activities
            (student_id, activity_name, description, activity_date)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            activity_query,
            (student_id, "Sports", "Playing football", "invaild-date")
        )

        connection.commit()

        print("Transaction Completed Successfully!")
        print("Student ID:", student_id)

    except Exception as error:
        connection.rollback()
        print("Transaction Failed!")
        print("Changes Rolled Back:", error)

    finally:
        if cursor:
            cursor.close()
        connection.close()