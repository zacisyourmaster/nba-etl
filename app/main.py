from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import create_engine, Session, select
from .config import DATABASE_URI
from . import models
from typing import Annotated

app = FastAPI()

engine = create_engine(DATABASE_URI)

    

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]

models.Base.metadata.create_all(bind=engine)
    

@app.get('/players/')
async def get_players( session: SessionDep, limit: int = 10):
    players = session.exec(select(models.PlayerStats).limit(limit)).all()
    return players
    