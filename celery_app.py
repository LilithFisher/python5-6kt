import time
from celery import Celery

# Используем SQLite вместо Redis в качестве брокера и хранилища результатов
celery_app = Celery(
    "worker",
    broker="sqla+sqlite:///celery_broker.sqlite",
    backend="db+sqlite:///celery_results.sqlite"
)
@celery_app.task(name="process_long_operation")
def process_long_operation(item_id: int, user_email: str) -> dict:
    time.sleep(10)
    return {
        "status": "completed",
        "item_id": item_id,
        "message": f"Уведомление успешно отправлено на {user_email}"
    }
