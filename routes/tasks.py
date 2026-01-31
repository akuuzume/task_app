from fastapi import APIRouter, Request, Query, HTTPException, Depends
from fastapi.responses import  HTMLResponse
from fastapi.templating import Jinja2Templates 

from models.pydantic_models import Task 
from models.sql_models import TaskDB 
from database import get_db 
from sqlalchemy.orm import Session
from typing import Optional


templates = Jinja2Templates(directory="templates")
router = APIRouter(prefix="/tasks",tags=["Task"])



@router.post("/",response_model=Task)
async def create_task(task:Task, db:Session=Depends(get_db)):
    new_task=TaskDB(**task.dict())
    db.add(new_task)
    db.commit()
    return new_task

@router.get("/",response_class=HTMLResponse)
async def accept_request(request:Request,min_priority:Optional[int]=Query(None,ge=1,le=5),db:Session=Depends(get_db)):
    query=db.query(TaskDB)
    if min_priority is not None:
        query=query.filter(TaskDB.priority>=min_priority)
    query= query.all()

    return templates.templateResponse("list_tasks.html",{"request":request,"query":query})

@router.get("/{id}",response_class=HTMLResponse)
async def task_id(id:int,request:Request,db:Session=Depends(get_db)):
    query=db.query(TaskDB).filter(TaskDB.id==id).first()

    if not query:
        raise HTTPException(status_code=404,detail="Task not found")
    else:
        return templates.TemplateResponse("task_detail.html",{"request":request,"query":query})

@router.get("/",response_class=HTMLResponse)
async def create_task(request:Request):
    return templates.TemplateResponse("create_task.html",{"request":request})