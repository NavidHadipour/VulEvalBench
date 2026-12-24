from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/query')
async def query_database(request: Request):
    query = request.json().get('query')
    if not query:
        raise HTTPException(status_code=400, detail='Query parameter is missing')

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    conn.close()

    return {'results': results}
