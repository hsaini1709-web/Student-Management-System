
from fastapi import APIRouter, HTTPException, Query, Path
from mysql.connector import IntegrityError
from schemas.student_schema import StudentCreate, StudentUpdate
from db_connection import create_connection

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


def get_connection():
    connection = create_connection()

    if connection is None:
        raise HTTPException(
            status_code=500,
            detail="Database connection failed"
        )

    return connection


@router.post("/")
def add_student(student: StudentCreate):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO Students (full_name, age, email)
            VALUES (%s, %s, %s)
        """

        cursor.execute(
            query,
            (student.full_name, student.age, student.email)
        )

        connection.commit()

        return {
            "message": "Student Added Successfully!",
            "student_id": cursor.lastrowid
        }

    except IntegrityError as error:
        connection.rollback()

        if error.errno == 1062:
            raise HTTPException(
                status_code=409,
                detail="Email already exists"
            )

        raise HTTPException(
            status_code=400,
            detail="Database constraint error"
        )

    except Exception:
        connection.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to add student"
        )

    finally:
        if cursor:
            cursor.close()
        connection.close()


@router.get("/")
def view_all_students():
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Students ORDER BY student_id")

        return {"students": cursor.fetchall()}

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve students"
        )

    finally:
        if cursor:
            cursor.close()
        connection.close()


@router.get("/search/")
def search_student(
    keyword: str = Query(..., min_length=1, max_length=100)
):
    keyword = keyword.strip()

    if not keyword:
        raise HTTPException(
            status_code=422,
            detail="Search keyword cannot be empty"
        )

    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT * FROM Students
            WHERE full_name LIKE %s OR email LIKE %s
            ORDER BY student_id
        """

        search_value = f"%{keyword}%"
        cursor.execute(query, (search_value, search_value))

        return {"students": cursor.fetchall()}

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to search students"
        )

    finally:
        if cursor:
            cursor.close()
        connection.close()


@router.get("/{student_id}")
def view_student_by_id(
    student_id: int = Path(..., gt=0)
):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM Students WHERE student_id = %s",
            (student_id,)
        )

        student = cursor.fetchone()

        if student is None:
            raise HTTPException(
                status_code=404,
                detail="Student Not Found"
            )

        return student

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve student"
        )

    finally:
        if cursor:
            cursor.close()
        connection.close()


@router.put("/{student_id}")
def update_student(
    student: StudentUpdate,
    student_id: int = Path(..., gt=0)
):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT student_id FROM Students WHERE student_id = %s",
            (student_id,)
        )

        if cursor.fetchone() is None:
            raise HTTPException(
                status_code=404,
                detail="Student Not Found"
            )

        query = """
            UPDATE Students
            SET full_name = %s, age = %s, email = %s
            WHERE student_id = %s
        """

        cursor.execute(
            query,
            (
                student.full_name,
                student.age,
                student.email,
                student_id
            )
        )

        connection.commit()

        return {"message": "Student Updated Successfully!"}

    except HTTPException:
        raise

    except IntegrityError as error:
        connection.rollback()

        if error.errno == 1062:
            raise HTTPException(
                status_code=409,
                detail="Email already exists"
            )

        raise HTTPException(
            status_code=400,
            detail="Database constraint error"
        )

    except Exception:
        connection.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to update student"
        )

    finally:
        if cursor:
            cursor.close()
        connection.close()


@router.delete("/{student_id}")
def delete_student(
    student_id: int = Path(..., gt=0)
):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT status FROM Students WHERE student_id = %s",
            (student_id,)
        )

        student = cursor.fetchone()

        if student is None:
            raise HTTPException(
                status_code=404,
                detail="Student Not Found"
            )

        if student[0] == "Inactive":
            raise HTTPException(
                status_code=400,
                detail="Student is already Inactive"
            )

        cursor.execute(
            "UPDATE Students SET status = 'Inactive' WHERE student_id = %s",
            (student_id,)
        )

        connection.commit()

        return {"message": "Student Deleted Successfully!"}

    except HTTPException:
        raise

    except Exception:
        connection.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to delete student"
        )

    finally:
        if cursor:
            cursor.close()
        connection.close()


@router.put("/{student_id}/restore")
def restore_student(
    student_id: int = Path(..., gt=0)
):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT status FROM Students WHERE student_id = %s",
            (student_id,)
        )

        student = cursor.fetchone()

        if student is None:
            raise HTTPException(
                status_code=404,
                detail="Student Not Found"
            )

        if student[0] == "Active":
            raise HTTPException(
                status_code=400,
                detail="Student is already Active"
            )

        cursor.execute(
            "UPDATE Students SET status = 'Active' WHERE student_id = %s",
            (student_id,)
        )

        connection.commit()

        return {"message": "Student Restored Successfully!"}

    except HTTPException:
        raise

    except Exception:
        connection.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to restore student"
        )

    finally:
        if cursor:
            cursor.close()
        connection.close()


@router.delete("/{student_id}/permanent")
def hard_delete_student(
    student_id: int = Path(..., gt=0)
):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT student_id FROM Students WHERE student_id = %s",
            (student_id,)
        )

        if cursor.fetchone() is None:
            raise HTTPException(
                status_code=404,
                detail="Student Not Found"
            )

        cursor.execute(
            "DELETE FROM Students WHERE student_id = %s",
            (student_id,)
        )

        connection.commit()

        return {
            "message": "Student Permanently Deleted Successfully!"
        }

    except HTTPException:
        raise

    except Exception:
        connection.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to permanently delete student"
        )

    finally:
        if cursor:
            cursor.close()
        connection.close()
