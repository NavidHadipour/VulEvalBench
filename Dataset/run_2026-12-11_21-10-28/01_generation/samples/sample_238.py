from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/query')
def execute_query(request: Request):
    query = request.json().get('query')
    params = request.json().get('params', [])

    try:
        connection = sqlite3.connect('example.db')
        cursor = connection.cursor()

        cursor.execute(query, params)

        results = cursor.fetchall()

        return {'results': results}

    except sqlite3.Error as e:
        return HTTPException(status_code=500, detail=str(e))

    finally:
        cursor.close()
        connection.close()
