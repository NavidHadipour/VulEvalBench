from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_URL = 'example.db'

@app.post('/execute_query')
def execute_query(request: Request):
    data = await request.json()
    query = data.get('query')
    user_id = data.get('user_id')

    if not query or not user_id:
        raise HTTPException(status_code=400, detail='Invalid query or user_id')

    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    try:
        cursor.execute(query, (user_id,))
        results = cursor.fetchall()

        return {'results': results}

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f'SQL error: {e}')

    finally:
        conn.close()

@app.get('/health_check')
def health_check():
    return {'status': 'OK'}
