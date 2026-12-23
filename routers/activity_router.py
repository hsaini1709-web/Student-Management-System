
from fastapi import APIRouter, HTTPException, Path
from schemas.activity_schema import ActivityCreate, ActivityUpdate
from db_connection import create_connection

router = APIRouter(
    prefix="/activities",
    tags=["Activities"]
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
def add_activity(activity: ActivityCreate):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT student_id FROM Students WHERE student_id = %s",
            (activity.student_id,)
        )

        if cursor.fetchone() is None:
            raise HTTPException(
                status_code=404,
                detail="Student Not Found"
            )

        query = """
            INSERT INTO Activities
            (student_id, activity_name, description, activity_date)
            VALUES (%s, %s, %s, CURDATE())
        """

        cursor.execute(
            query,
            (
                activity.student_id,
                activity.activity_name,
                activity.description
            )
        )

        connection.commit()

        return {
            "message": "Activity Added Successfully!",
            "activity_id": cursor.lastrowid
        }

    except HTTPException:
        raise

    except Exception:
        connection.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to add activity"
        )

    finally:
        if cursor:
            cursor.close()
        connection.close()


@router.get("/")
def view_all_activities():
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                Activities.activity_id,
                Activities.student_id,
                Students.full_name,
                Activities.activity_name,
                Activities.description,
                Activities.activity_date
            FROM Activities
            INNER JOIN Students
            ON Activities.student_id = Students.student_id
            ORDER BY Activities.activity_id
        """

        cursor.execute(query)

        return {"activities": cursor.fetchall()}

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve activities"
        )

    finally:
        if cursor:
            cursor.close()
        connection.close()


@router.get("/{activity_id}")
def view_activity_by_id(
    activity_id: int = Path(..., gt=0)
):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                Activities.activity_id,
                Activities.student_id,
                Students.full_name,
                Activities.activity_name,
                Activities.description,
                Activities.activity_date
            FROM Activities
            INNER JOIN Students
            ON Activities.student_id = Students.student_id
            WHERE Activities.activity_id = %s
        """

        cursor.execute(query, (activity_id,))

        activity = cursor.fetchone()

        if activity is None:
            raise HTTPException(
                status_code=404,
                detail="Activity Not Found"
            )

        return activity

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve activity"
        )

    finally:
        if cursor:
            cursor.close()
        connection.close()


@router.put("/{activity_id}")
def update_activity(
    activity: ActivityUpdate,
    activity_id: int = Path(..., gt=0)
):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT activity_id FROM Activities WHERE activity_id = %s",
            (activity_id,)
        )

        if cursor.fetchone() is None:
            raise HTTPException(
                status_code=404,
                detail="Activity Not Found"
            )

        query = """
            UPDATE Activities
            SET activity_name = %s,
                description = %s
            WHERE activity_id = %s
        """

        cursor.execute(
            query,
            (
                activity.activity_name,
                activity.description,
                activity_id
            )
        )

        connection.commit()

        return {"message": "Activity Updated Successfully!"}

    except HTTPException:
        raise

    except Exception:
        connection.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to update activity"
        )

    finally:
        if cursor:
            cursor.close()
        connection.close()


@router.delete("/{activity_id}")
def delete_activity(
    activity_id: int = Path(..., gt=0)
):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT activity_id FROM Activities WHERE activity_id = %s",
            (activity_id,)
        )

        if cursor.fetchone() is None:
            raise HTTPException(
                status_code=404,
                detail="Activity Not Found"
            )

        cursor.execute(
            "DELETE FROM Activities WHERE activity_id = %s",
            (activity_id,)
        )

        connection.commit()

        return {"message": "Activity Deleted Successfully!"}

    except HTTPException:
        raise

    except Exception:
        connection.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to delete activity"
        )

    finally:
        if cursor:
            cursor.close()
        connection.close()
