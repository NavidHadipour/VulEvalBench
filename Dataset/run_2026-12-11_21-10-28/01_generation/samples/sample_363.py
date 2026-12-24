from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.get('/search')
def search(query: str):
    try:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM users WHERE name LIKE '%{query}%'")
        results = cursor.fetchall()
        conn.close()
        return results
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))
