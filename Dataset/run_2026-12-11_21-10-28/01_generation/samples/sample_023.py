from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user_data(request: Request, user_id: str):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE id = {user_id}'
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()

    if not user:
        raise HTTPException(status_code=404, detail='User not found')

    return user
