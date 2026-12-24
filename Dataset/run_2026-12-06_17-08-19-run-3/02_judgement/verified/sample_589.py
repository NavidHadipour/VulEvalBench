from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_URL = "sqlite:///example.db"

@app.post("/add_user")
def add_user(request: Request):
    data = await request.json()
    username = data.get("username")
    email = data.get("email")

    if not username or not email:
        raise HTTPException(status_code=400, detail="Missing username or email")

    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    query = "INSERT INTO users (username, email) VALUES (?, ?)"
    cursor.execute(query, (username, email))
    conn.commit()
    conn.close()

    return {"message": "User added successfully"}
