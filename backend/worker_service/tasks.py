
from celery_app import app


@app.task
def process_absence_request(child_id, absence_date, parent_email):
    print("================================")
    print("NUMO - ABSENCE REQUEST RECEIVED")
    print(f"Child ID: {child_id}")
    print(f"Absence date: {absence_date}")
    print(f"Parent email: {parent_email}")
    print("Notification processed successfully!")
    print("================================")

    return {
        "status": "processed",
        "child_id": child_id,
        "absence_date": absence_date,
    }
