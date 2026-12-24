from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user_data(username: str):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    conn.close()
    if user is None:
        raise HTTPException(status_code=404, detail='User not found')
    return user

@app.get('/user/{username}')
def read_user(username: str):
    try:
        user_data = get_user_data(username)
        return user_data
    except HTTPException as e:
        return e.detail

@app.post('/user')
def create_user(request: Request):
    data = await request.json()
    username = data.get('username', '')
    password = data.get('password', '')

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
    conn.commit()
    conn.close()

    return {'message': 'User created successfully'}

@app.put('/user/{username}')
def update_user(username: str, request: Request):
    data = await request.json()
    username = data.get('username', '')
    password = data.get('password', '')

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET username = ?, password = ? WHERE username = ?', (username, password, username))
    conn.commit()
    conn.close()

    return {'message': 'User updated successfully'}

@app.delete('/user/{username}')
def delete_user(username: str):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM users WHERE username = ?', (username,))
    conn.commit()
    conn.close()

    return {'message': 'User deleted successfully'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
