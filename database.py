from sqlalchemy import create_engine
from fastapi import FastAPI
from sqlalchemy.orm import declarative_base,sessionmaker

Database_URL= "sqlite:///./tasks.db"

engine=create_engine(Database_URL,
                    connect_args={"check_same_thread":False})

Session_Local=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base=declarative_base()

async def get_db():
    db=Session_Local()

    try:
        yield db
    finally:
        db.close()



