from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base , engine
from routers import auth , students
import models.user
import models.student
Base.metadata.create_all(bind=engine)
app=FastAPI(title="Tharun Management API",version="1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
app.include_router(auth.router,prefix="/auth",tags=["authentication"])
app.include_router(students.router,prefix="/students",tags=["students"])

@app.get("/")
def root():
    return {"message":"welcome to tharun management API"}
from dotenv import load_dotenv
load_dotenv()  