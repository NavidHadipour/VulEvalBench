from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/query')
async def query_db(request: Request):
    try:
        data = await request.json()
        query = 'SELECT * FROM users WHERE username = ?'
        params = (data['username'],)
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
        cursor.execute(query, params)
        result = cursor.fetchall()
        conn.close()
        return {'results': result}

    except HTTPException as e:
        return {'error': str(e)}, e.status_code
