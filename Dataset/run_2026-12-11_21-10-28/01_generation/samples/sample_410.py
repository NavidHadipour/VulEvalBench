from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/api/query')
def run_query(request: Request):
    data = await request.json()
    query = data.get('query')
    if not query:
        raise HTTPException(status_code=400, detail='Query parameter is missing')

    connection = sqlite3.connect('database.db')
    cursor = connection.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    connection.close()

    return {'results': results}
