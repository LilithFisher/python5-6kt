import app
from fastapi import FastAPI
from celery.result import AsyncResult
from celery_app import celery_app, process_long_operation
from graphql_schema import graphql_app



app = FastAPI()

app.include_router(graphql_app, prefix="/graphql")
#Эндпоинт, запускающий фоновую задачу
@app.post("/items/{item_id}/notify")
async def trigger_notification(item_id: int, email: str):
    task = process_long_operation.delay(item_id=item_id, user_email=email)
    return {
        "message": "Задача поставлена в очередь",
        "task_id": task.id
    }
#Эндпоинт проверки статуса задачи по её ID
@app.get("/tasks/{task_id}")
async def get_task_status(task_id: str):
    task_result = AsyncResult(task_id, app=celery_app)

    response = {
        "task_id": task_id,
        "status": task_result.status,
        "result": None
    }
    if task_result.ready():
        response["result"] = task_result.result
    return response
