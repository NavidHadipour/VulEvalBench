from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/users')
def create_user(user_data: dict):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO users (name, email, age) VALUES (?, ?, ?)',
                     (user_data['name'], user_data['email'], user_data['age']))
    conn.commit()
    conn.close()
    return {'message': 'User created successfully'}

@app.get('/users/{user_id}')
def get_user(user_id: int):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()
    if user is None:
        raise HTTPException(status_code=404, detail='User not found')
    return user

@app.put('/users/{user_id}')
def update_user(user_id: int, user_data: dict):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET name = ?, email = ?, age = ? WHERE id = ?',
                     (user_data['name'], user_data['email'], user_data['age'], user_id))
    conn.commit()
    conn.close()
    return {'message': 'User updated successfully'}

@app.delete('/users/{user_id}')
def delete_user(user_id: int):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
    conn.commit()
    conn.close()
    return {'message': 'User deleted successfully'}

@app.get('/users')
def get_all_users(limit: int = 10, offset: int = 0):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users LIMIT ? OFFSET ?', (limit, offset))
    users = cursor.fetchall()
    conn.close()
    return users
