from sqlalchemy import Column, Integer, String
from database import Base  # <--- Ye line hona zaroori hai

class Employee(Base):  # <--- Yahan Base ko bracket mein dena zaroori hai
    __tablename__ = "employee"
    id = Column(Integer, primary_key=True, index=True)
    emp_name = Column(String(100))
    emp_age = Column(Integer)
    emp_city = Column(String(100))

   