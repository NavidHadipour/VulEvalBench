from fastapi import FastAPI, Request, HTTPException
import sqlite3
from typing import Optional

app = FastAPI()

@app.post('/users')
def create_user(request: Request):
    user_data = await request.json()
    username = user_data.get('username')
    password = user_data.get('password')

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
    conn.commit()
    conn.close()

    return {'message': 'User created'}
