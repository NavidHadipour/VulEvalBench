from flask import request

from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user(request: Request, user_id: str):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE id = '{user_id}'"
    cursor.execute(query)
    user = cursor.fetchone()

    conn.close()

    if user is None:
        raise HTTPException(status_code=404, detail='User not found')

    return user

@app.get('/users/{user_id}')
def read_user(user_id: str):
    return get_user(request, user_id)
