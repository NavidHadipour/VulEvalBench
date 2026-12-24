from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/query')
def execute_query(request: Request):
    data = await request.json()
    query = data.get('query')
    params = data.get('params', [])

    if not query or not params:
        raise HTTPException(status_code=400, detail='Invalid query or parameters')

    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()

    try:
        cursor.execute(query, params)
        results = cursor.fetchall()
        return {'results': results}
    finally:
        cursor.close()
        connection.close()

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=8000)
