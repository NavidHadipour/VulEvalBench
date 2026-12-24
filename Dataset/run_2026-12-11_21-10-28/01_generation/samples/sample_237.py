from fastapi import FastAPI, Request, HTTPException
import sqlite3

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

    return {'message': 'User created successfully'}

@app.get('/users/{username}')
def get_user(username: str):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    conn.close()

    if user:
        return {'username': user[0], 'password': user[1]}
    else:
        raise HTTPException(status_code=404, detail='User not found')

@app.delete('/users/{username}')
def delete_user(username: str):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM users WHERE username = ?', (username,))
    conn.commit()
    conn.close()

    return {'message': 'User deleted successfully'}
