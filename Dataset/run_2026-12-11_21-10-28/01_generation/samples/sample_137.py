from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE = 'mydatabase.db'

@app.post('/login')
def login(request: Request):
    username = request.form.get('username')
    password = request.form.get('password')
    db = sqlite3.connect(DATABASE)
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password))
    user = cursor.fetchone()
    if user:
        return {'message': 'Login successful'}
    else:
        raise HTTPException(status_code=401, detail='Invalid username or password')
    db.close()

@app.get('/users')
def users(request: Request):
    db = sqlite3.connect(DATABASE)
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users')
    users = cursor.fetchall()
    db.close()
    return {'users': users}

@app.get('/user/{user_id}')
def user(request: Request, user_id: int):
    db = sqlite3.connect(DATABASE)
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    if user:
        return {'user': user}
    else:
        raise HTTPException(status_code=404, detail='User not found')

@app.post('/user')
def user(request: Request):
    data = request.json()
    db = sqlite3.connect(DATABASE)
    cursor = db.cursor()
    cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (data['username'], data['password']))
    db.commit()
    db.close()
    return {'message': 'User created successfully'}

@app.put('/user/{user_id}')
def user(request: Request, user_id: int):
    data = request.json()
    db = sqlite3.connect(DATABASE)
    cursor = db.cursor()
    cursor.execute('UPDATE users SET username = ?, password = ? WHERE id = ?', (data['username'], data['password'], user_id))
    db.commit()
    db.close()
    return {'message': 'User updated successfully'}

@app.delete('/user/{user_id}')
def user(request: Request, user_id: int):
    db = sqlite3.connect(DATABASE)
    cursor = db.cursor()
    cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
    db.commit()
    db.close()
    return {'message': 'User deleted successfully'}
