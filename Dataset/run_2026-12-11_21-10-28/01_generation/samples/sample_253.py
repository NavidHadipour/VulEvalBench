from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_data(query: str):
    connection = sqlite3.connect('database.db')
    cursor = connection.cursor()
    result = cursor.execute(query).fetchall()
    connection.close()
    return result

@app.get('/data')
def search_data(request: Request):
    search_query = request.query_params.get('search', '')
    query = f"SELECT * FROM users WHERE username LIKE '%{search_query}%'"
    try:
        data = get_data(query)
        return {'data': data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
