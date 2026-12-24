from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_data(query: str):
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute(query)
        result = cursor.fetchall()
        conn.close()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/data')
def get_data_route(request: Request):
    query = request.query_params.get('query', '')
    return get_data(query)
