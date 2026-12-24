from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_URL = 'example.db'

@app.post('/query')
async def query_db(request: Request):
    user_input = (await request.json())['user_input']
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))
    result = cursor.fetchall()
    conn.close()
    return result
