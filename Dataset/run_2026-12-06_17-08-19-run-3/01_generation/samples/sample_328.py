from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE username = \'{username}\''
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    return user

@app.get('/user/{username}')
def get_user_endpoint(request: Request, username: str):
    user = get_user(username)
    if user is None:
        raise HTTPException(status_code=404, detail='User not found')
    return {'username': user[0], 'email': user[1]}
