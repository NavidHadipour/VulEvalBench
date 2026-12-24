from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/login')
def login(request: Request):
    data = await request.json()
    username = data.get('username')
    password = data.get('password')

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username=? AND password=?', (username, password))
    user = cursor.fetchone()
    conn.close()

    if user:
        return {'message': 'Login successful'}
    else:
        raise HTTPException(status_code=401, detail='Invalid username or password')
