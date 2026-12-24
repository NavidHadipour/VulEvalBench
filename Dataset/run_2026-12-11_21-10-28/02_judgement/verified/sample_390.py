from fastapi import FastAPI, Request, HTTPException
import sqlite3
from typing import List, Dict

app = FastAPI()

DATABASE = 'example.db'

@app.get('/users/')
def get_users(request: Request) -> List[Dict[str, str]]:
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('SELECT id, name FROM users')
    users = cursor.fetchall()
    conn.close()

    return [{
        'id': user[0],
        'name': user[1]
    } for user in users]

@app.get('/users/{user_id}/')
def get_user(user_id: int, request: Request) -> Dict[str, str] or None:
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('SELECT id, name FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()

    return {
        'id': user[0],
        'name': user[1]
    } if user else None
