import os
from celery import Celery

app = Celery(
    "numo_worker",
    broker=os.getenv(
        "CELERY_BROKER_URL",
        "amqp://guest:guest@localhost:5672//"
    ),
    include=["tasks"],
)

app.conf.update(
    result_backend="rpc://",
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Africa/Algiers",
    enable_utc=True,
)