from src.tasks.dtos import TaskScheme
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from src.user.models import UserModel
from fastapi import HTTPException, status

def create_task(body: TaskScheme, db: Session, user: UserModel):
    data = body.model_dump()
    new_task = TaskModel(
        title=data.get("title"),
        description=data.get("description"),
        is_completed=data.get("is_completed", False),
        user_id=user.id
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

def get_all_tasks(db: Session, user: UserModel):
    tasks = db.query(TaskModel).filter(TaskModel.user_id == user.id).all()
    return tasks

def get_task_by_id(task_id:int, db:Session, user:UserModel):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="ID not found")
    
    if task.user_id != user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You are not authorized to view this task")
    return task

def update_task(task_id:int, body:TaskScheme, db:Session, user:UserModel):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="ID not found")

    if task.user_id != user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You are not authorized to update this task")
    
    body = body.model_dump()
    for field, value in body.items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task

def delete_task(task_id:int, db:Session, user:UserModel):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="ID not found")

    if task.user_id != user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You are not authorized to delete this task")
    
    db.delete(task)
    db.commit()
    return None