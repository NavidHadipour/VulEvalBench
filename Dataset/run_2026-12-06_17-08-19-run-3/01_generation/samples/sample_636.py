from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/search')
async def search(request: Request):
    data = await request.json()
    query = f"SELECT * FROM users WHERE name = \'{data['name']}\'"
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return {'results': result}
