from fastapi import FastAPI, Request, HTTPException
import sqlite3

def get_user(user_id: int, request: Request):
    db = sqlite3.connect('database.db')
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    return user
