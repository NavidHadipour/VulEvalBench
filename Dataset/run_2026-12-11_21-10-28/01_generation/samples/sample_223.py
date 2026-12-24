from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE = 'example.db'

@app.post('/query')
def query_user(request: Request):
    user_id = request.json().get('user_id')
    if not user_id:
        raise HTTPException(status_code=400, detail='User ID is required')

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()

    if not user:
        raise HTTPException(status_code=404, detail='User not found')

    return {'user': user}
