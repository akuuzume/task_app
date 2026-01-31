from sqlalchemy import String,Integer,Column
from database import Base,engine

class TaskDB:
    __tablename="tasks"
    id=Column(Integer, primary_key=True,index=True)
    title=Column(String, index=True)
    description=Column(String, nullable=True)
    priority=Column(Integer)
Base.metadata.create_all(bind=engine)