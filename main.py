# main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
import httpx
import json

import models, schemas
from database import SessionLocal, engine, Base

# -------------------------------
# Table Creation (Jaise hi app start hoga, table ban jayegi)
# -------------------------------
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="First App",
    description="First FastAPI Application",
    version="1.0.0"
)

# -------------------------------
# Database Dependency
# -------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------------------------------
# Health Check
# -------------------------------
@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "status": "healthy",
            "database": "connected"
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Database connection error: {str(e)}"
        )

# -------------------------------
# Home
# -------------------------------
@app.get("/")
def home():
    return {"Hello": "World"}

# -------------------------------
# External APIs (DummyJSON)
# -------------------------------
@app.get("/users")
async def get_users():
    async with httpx.AsyncClient() as client:
        response = await client.get("https://dummyjson.com/users")
        return response.json()

# -------------------------------
# Get All Staff
# -------------------------------
@app.get("/staff")
def get_all_staff(db: Session = Depends(get_db)):
    staff = db.query(models.Employee).all()
    return staff

# -------------------------------
# Get Staff By ID
# -------------------------------
@app.get("/staff/{staff_id}")
def get_staff(staff_id: int, db: Session = Depends(get_db)):
    staff = db.query(models.Employee).filter(
        models.Employee.id == staff_id
    ).first()

    if not staff:
        raise HTTPException(
            status_code=404,
            detail="Staff not found"
        )
    return staff

# -------------------------------
# Bulk Upload Staff (Reads JSON file)
# -------------------------------
@app.post("/staff/bulk-upload")
def bulk_upload_staff(db: Session = Depends(get_db)):
    try:
        # File ka naam exact match hona chahiye
        with open("staffdata.json", "r") as f:
            staff_list = json.load(f)

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Error reading file: {str(e)}"
        )

    created = []

    # Loop to add each employee to database
    for item in staff_list:
        new_staff = models.Employee(
            emp_name=item["emp_name"],
            emp_age=item["emp_age"],
            emp_city=item["emp_city"]
        )
        db.add(new_staff)
        created.append(new_staff)

    db.commit()

    for staff in created:
        db.refresh(staff)

    return {
        "Inserted": len(created),
        "staff": created
    }