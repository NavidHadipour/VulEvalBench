from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.get('/search')
def search(query: str, db_path: str = 'database.db') -> list:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE username LIKE ?'

    cursor.execute(query, ('%{}%'.format(query),))

    results = cursor.fetchall()

    conn.close()

    return results
