from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user(user_id: int):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'

    cursor.execute(query, (user_id,))

    result = cursor.fetchone()

    conn.close()

    if result is None:
        raise HTTPException(status_code=404, detail='User not found')

    return result

@app.get('/users/{user_id}')
def read_user(user_id: int):
    return get_user(user_id)
