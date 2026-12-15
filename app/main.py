from fastapi import FastAPI

from app import models_reservas
from app.database import Base, engine
from app.routes import reservas

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(reservas.router)
