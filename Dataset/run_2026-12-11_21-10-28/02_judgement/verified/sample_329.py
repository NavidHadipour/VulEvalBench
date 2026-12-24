from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_NAME = 'example.db'

@app.post('/search')
def search(query: str, params: Request):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE name = ?', (query,))
    results = cursor.fetchall()
    conn.close()
    return results
