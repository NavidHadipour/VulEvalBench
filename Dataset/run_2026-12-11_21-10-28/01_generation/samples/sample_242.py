from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.get('/query')
async def get_data(query: str):
    try:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()

        cursor.execute(query)

        results = cursor.fetchall()

        conn.close()

        return results
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))
