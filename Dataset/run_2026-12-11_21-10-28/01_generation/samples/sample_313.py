from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def fetch_user_data(user_id: int):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))
    user = cursor.fetchone()
    conn.close()
    if user is None:
        raise HTTPException(status_code=404, detail='User not found')
    return user

@app.get('/users/{user_id}')
def get_user(user_id: int):
    return fetch_user_data(user_id)
