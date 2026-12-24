from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user(username: str) -> dict:
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (username,))
    user = cursor.fetchone()
    
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    
    conn.close()
    
    return user

@app.get('/user/{username}')
def get_user_endpoint(username: str) -> dict:
    try:
        user = get_user(username)
        return user
    except HTTPException as e:
        return e.detail
