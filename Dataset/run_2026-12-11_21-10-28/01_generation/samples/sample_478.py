from fastapi import FastAPI, Request, HTTPException
import sqlite3
from typing import Union

app = FastAPI()

DATABASE = 'example.db'

@app.post('/search')
def search(query: str, request: Request):
    try:
        with sqlite3.connect(DATABASE) as conn:
            cursor = conn.cursor()
            cursor.execute(f'SELECT * FROM users WHERE username LIKE %s', (query,))
            results = cursor.fetchall()
            return results

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))
