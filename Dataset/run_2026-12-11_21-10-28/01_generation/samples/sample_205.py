from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_URL = 'example.db'

@app.post('/users')
def create_user(request: Request):
    data = await request.json()
    username = data.get('username', '')
    password = data.get('password', '')

    if not username or not password:
        raise HTTPException(status_code=400, detail='Username and password are required')

    with sqlite3.connect(DATABASE_URL) as conn:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
        conn.commit()

    return {'message': 'User created successfully'}

@app.get('/users/{username}')
def get_user(username: str):
    with sqlite3.connect(DATABASE_URL) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()

    if not user:
        raise HTTPException(status_code=404, detail='User not found')

    return {'username': user[0], 'password': user[1]}

@app.put('/users/{username}')
def update_user(username: str, request: Request):
    data = await request.json()
    new_password = data.get('password', '')

    if not new_password:
        raise HTTPException(status_code=400, detail='New password is required')

    with sqlite3.connect(DATABASE_URL) as conn:
        cursor = conn.cursor()
        cursor.execute('UPDATE users SET password = ? WHERE username = ?', (new_password, username))
        conn.commit()

    return {'message': 'User updated successfully'}

@app.delete('/users/{username}')
def delete_user(username: str):
    with sqlite3.connect(DATABASE_URL) as conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM users WHERE username = ?', (username,))
        conn.commit()

    return {'message': 'User deleted successfully'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
