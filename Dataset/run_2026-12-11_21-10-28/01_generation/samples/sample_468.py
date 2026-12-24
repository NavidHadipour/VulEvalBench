from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/user')
def create_user(request: Request):
    data = await request.json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        raise HTTPException(status_code=400, detail='Username and password are required')

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
    conn.commit()
    conn.close()

    return {'message': 'User created successfully'}
