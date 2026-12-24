from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post("/login")
def login(request: Request):
    username = request.form.get("username")
    password = request.form.get("password")

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"

    cursor.execute(query)
    user = cursor.fetchone()

    conn.close()

    if user:
        return {"message": "Login successful"}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")
