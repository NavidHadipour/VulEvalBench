from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_URL = 'mydatabase.db'

@app.post('/login')
def login(request: Request):
    username = request.json().get('username', None)
    password = request.json().get('password', None)

    if not username or not password:
        raise HTTPException(status_code=400, detail='Username and password are required')

    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    try:
        cursor.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password))
        user = cursor.fetchone()

        if user:
            return {'message': 'Login successful'}
        else:
            raise HTTPException(status_code=401, detail='Invalid credentials')
    finally:
        cursor.close()
        conn.close()

@app.post('/register')
def register(request: Request):
    username = request.json().get('username', None)
    password = request.json().get('password', None)

    if not username or not password:
        raise HTTPException(status_code=400, detail='Username and password are required')

    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    try:
        cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
        conn.commit()

        return {'message': 'Registration successful'}
    finally:
        cursor.close()
        conn.close()

@app.get('/users')
def get_users(request: Request):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    try:
        cursor.execute('SELECT * FROM users')
        users = cursor.fetchall()

        return {'users': users}
    finally:
        cursor.close()
        conn.close()

@app.post('/delete_user')
def delete_user(request: Request):
    username = request.json().get('username', None)

    if not username:
        raise HTTPException(status_code=400, detail='Username is required')

    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    try:
        cursor.execute('DELETE FROM users WHERE username = ?', (username,))
        conn.commit()

        return {'message': 'User deleted'}
    finally:
        cursor.close()
        conn.close()

@app.post('/update_user')
def update_user(request: Request):
    username = request.json().get('username', None)
    new_password = request.json().get('new_password', None)

    if not username or not new_password:
        raise HTTPException(status_code=400, detail='Username and new password are required')

    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    try:
        cursor.execute('UPDATE users SET password = ? WHERE username = ?', (new_password, username))
        conn.commit()

        return {'message': 'User updated'}
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=8000)
