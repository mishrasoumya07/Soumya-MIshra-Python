#database.py
from sqlalchemy import create_engine
# 2. declarative_base: Ye ek khali naksha (blueprint) banata hai jisse aage saari tables banengi.
# 3. sessionmaker: Har nayi request par DB se baat karne ke liye ek temporary connection banati hai.
from sqlalchemy.orm import declarative_base,sessionmaker
from urllib.parse import quote_plus

# MySQL password (safe format mein)
password = quote_plus("root")

# MySQL connection URL
DATABASE_URL = f"mysql+pymysql://root:{password}@localhost:3306/fast_api_db"

# Create database engine
engine = create_engine(DATABASE_URL)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all database models
Base=declarative_base()

