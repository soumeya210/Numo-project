
from celery import Celery
from django.conf import settings

celery_client = Celery(
    "numo_api",
    broker=settings.CELERY_BROKER_URL,
)


def send_absence_task(child_id, absence_date, parent_email):
    task = celery_client.send_task(
        "tasks.process_absence_request",
        args=[
            child_id,
            absence_date,
            parent_email,
        ],
    )

    return task.id
