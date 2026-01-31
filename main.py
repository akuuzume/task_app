from fastapi import FastAPI
from routes.tasks import router as tasks_router

app=FastAPI()
app.include_router(tasks_router)

@app.get("/")
async def root():
    return {"message":"Welcome"}
