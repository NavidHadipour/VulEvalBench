from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/query')
def execute_query(query: str, request: Request):
    try:
        connection = sqlite3.connect('example.db')
        cursor = connection.cursor()

        cursor.execute(query)

        results = cursor.fetchall()

        connection.close()

        return {'results': results}

    except sqlite3.Error as e:
        connection.close()
        raise HTTPException(status_code=500, detail=str(e))
