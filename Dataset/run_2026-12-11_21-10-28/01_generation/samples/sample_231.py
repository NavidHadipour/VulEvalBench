from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_URL = 'example.db'

@app.post('/query')
def query_data(request: Request):
    data = request.json()
    query = data.get('query')
    params = data.get('params', [])

    if not query or not params:
        raise HTTPException(status_code=400, detail='Missing query or params')

    with sqlite3.connect(DATABASE_URL) as conn:
        cursor = conn.cursor()

        try:
            cursor.execute(query, params)
            results = cursor.fetchall()
            return results
        except sqlite3.Error as e:
            raise HTTPException(status_code=500, detail=f'SQL error: {str(e)}')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
