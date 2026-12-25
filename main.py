
from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
import sqlite3

app = FastAPI(
    title="Brain Tumor Detection Backend",
    version="1.0.0",
    description="Backend APIs for Brain Tumor Detection System"
)

# Database connection
def get_db_connection():
    conn = sqlite3.connect("users.db")
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def create_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


create_table()


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to Brain Tumor Detection System",
        "status": "Backend is running"
    }


# Health Check API
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Brain Tumor Backend is working"
    }


# User Data Model
class User(BaseModel):
    name: str = Field(min_length=1)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Name cannot be empty")

        return value


# Create User API
@app.post("/user")
def create_user(user: User):
    conn = get_db_connection()

    cursor = conn.execute(
        "INSERT INTO users (name) VALUES (?)",
        (user.name,)
    )

    user_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return {
        "message": "User saved successfully",
        "user_id": user_id,
        "name": user.name
    }


# Get All Users API
@app.get("/users")
def get_users():
    conn = get_db_connection()

    users = conn.execute(
        "SELECT * FROM users"
    ).fetchall()

    conn.close()

    return {
        "users": [dict(user) for user in users]
    }
