from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_URL = 'example.db'

def get_user(username: str):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE username = \'{username}\''
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result

@app.get('/users/{username}')
def get_user_endpoint(username: str):
    user = get_user(username)
    if user is None:
        raise HTTPException(status_code=404, detail='User not found')
    return user

@app.post('/users')
def create_user(request: Request):
    data = await request.json()
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        raise HTTPException(status_code=400, detail='Username and password are required')
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    query = f'INSERT INTO users (username, password) VALUES (\'{username}\', \'{password}\')'
    cursor.execute(query)
    conn.commit()
    conn.close()
    return {'message': 'User created successfully'}

@app.put('/users/{username}')
def update_user(username: str, request: Request):
    data = await request.json()
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        raise HTTPException(status_code=400, detail='Username and password are required')
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    query = f'UPDATE users SET username = \'{username}\', password = \'{password}\' WHERE username = \'{username}\''
    cursor.execute(query)
    conn.commit()
    conn.close()
    return {'message': 'User updated successfully'}

@app.delete('/users/{username}')
def delete_user(username: str):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    query = f'DELETE FROM users WHERE username = \'{username}\''
    cursor.execute(query)
    conn.commit()
    conn.close()
    return {'message': 'User deleted successfully'}
