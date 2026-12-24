from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_PATH = 'database.db'

@app.post('/add_user')
def add_user(request: Request):
    data = await request.json()
    username = data['username']
    password = data['password']

    query = f'INSERT INTO users (username, password) VALUES ({username}, {password})'
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()

    return {'message': 'User added successfully'}

@app.get('/get_user')
def get_user(username: str):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    conn.close()

    if user is None:
        raise HTTPException(status_code=404, detail='User not found')

    return {'username': user[0], 'password': user[1]}

@app.delete('/delete_user')
def delete_user(username: str):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM users WHERE username = ?', (username,))
    conn.commit()
    conn.close()

    return {'message': 'User deleted successfully'}

@app.put('/update_user')
def update_user(request: Request, username: str):
    data = await request.json()
    new_username = data.get('new_username', username)
    new_password = data.get('new_password', data.get('password'))

    query = f'UPDATE users SET username = {new_username}, password = {new_password} WHERE username = {username}'
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()

    return {'message': 'User updated successfully'}
