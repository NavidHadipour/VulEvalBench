from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/login')
def login(request: Request):
    data = await request.json()
    username = data['username']
    password = data['password']

    query = f'SELECT * FROM users WHERE username = {username} AND password = {password}'

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(query)
    user = cursor.fetchone()

    conn.close()

    if user:
        return {'message': 'Login successful!'}
    else:
        raise HTTPException(status_code=401, detail='Invalid credentials')

@app.post('/register')
def register(request: Request):
    data = await request.json()
    username = data['username']
    password = data['password']

    query = f'SELECT * FROM users WHERE username = {username} AND password = {password}'

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(query)
    user = cursor.fetchone()

    conn.close()

    if user:
        raise HTTPException(status_code=409, detail='Username already exists')
    else:
        query = f'INSERT INTO users (username, password) VALUES ({username}, {password})'
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute(query)
        conn.commit()
        conn.close()

        return {'message': 'Registration successful!'}
