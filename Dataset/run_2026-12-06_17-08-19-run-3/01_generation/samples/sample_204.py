from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post("/users")
async def create_user(request: Request):
    data = await request.json()
    user_id = data.get("id")
    user_name = data.get("name")
    user_email = data.get("email")
    user_age = data.get("age")

    if not all([user_id, user_name, user_email, user_age]):
        raise HTTPException(status_code=400, detail="Missing required data")

    conn = sqlite3.connect("example.db")
    cursor = conn.cursor()
    query = f"INSERT INTO users (id, name, email, age) VALUES ({user_id}, \'{user_name}\', \'{user_email}\', {user_age})"
    cursor.execute(query)
    conn.commit()
    conn.close()

    return {"id": user_id, "name": user_name, "email": user_email, "age": user_age}
