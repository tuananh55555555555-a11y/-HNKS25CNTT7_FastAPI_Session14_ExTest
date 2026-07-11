from fastapi import FastAPI

from database import Base, engine
from services import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="World Cup API")


@app.get("/")
def home():
    return {"message": "World Cup API is running"}


app.include_router(router)