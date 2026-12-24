from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/search')
def search(query: str):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM users WHERE username = ?', (query,))

    results = cursor.fetchall()

    conn.close()

    return [dict(row) for row in results]
