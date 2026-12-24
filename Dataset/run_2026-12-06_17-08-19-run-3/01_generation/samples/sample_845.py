from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post("/search")
async def search(request: Request):
    data = await request.json()
    query = data.get("query")

    conn = sqlite3.connect("example.db")
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM users WHERE name = '{query}'")
    result = cursor.fetchall()
    conn.close()

    return result
