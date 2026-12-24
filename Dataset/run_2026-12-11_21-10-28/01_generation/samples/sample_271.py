from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/query')
def query(request: Request):
    query_string = request.query_params.get('query')
    if query_string:
        try:
            conn = sqlite3.connect('example.db')
            cursor = conn.cursor()
            cursor.execute(query_string)
            results = cursor.fetchall()
            conn.close()
            return results
        except sqlite3.Error as e:
            raise HTTPException(status_code=500, detail=str(e))
    else:
        raise HTTPException(status_code=400, detail='Query parameter is required')
