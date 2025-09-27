from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter()

class Task(BaseModel):
    id: int
    title: str
    completed: bool = False

tasks_db: List[Task] = []

@router.get("/", response_model=List[Task])
def list_tasks():
    return tasks_db

@router.post("/", response_model=Task)
def create_task(task: Task):
    tasks_db.append(task)
    return task

@router.put("/{task_id}", response_model=Task)
def update_task(task_id: int, updated: Task):
    for idx, t in enumerate(tasks_db):
        if t.id == task_id:
            tasks_db[idx] = updated
            return updated
    raise HTTPException(status_code=404, detail="Task not found")

@router.delete("/{task_id}")
def delete_task(task_id: int):
    for t in tasks_db:
        if t.id == task_id:
            tasks_db.remove(t)
            return {"message": "Task deleted"}
    raise HTTPException(status_code=404, detail="Task not found")
