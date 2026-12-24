from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def query_database(data):
    query = "SELECT * FROM users WHERE username = ?"
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, (data,))
    result = cursor.fetchall()
    conn.close()
    return result

@app.get('/users')
def get_users(request: Request, username: str):
    users = query_database(username)
    if not users:
        raise HTTPException(status_code=404, detail='User not found')
    return users

@app.post('/users')
def create_user(request: Request, user_data: dict):
    query = "INSERT INTO users (username, email) VALUES (?, ?)"
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, (user_data['username'], user_data['email']))
    conn.commit()
    conn.close()
    return {'message': 'User created successfully'}

@app.put('/users/{username}')
def update_user(request: Request, username: str, user_data: dict):
    query = "UPDATE users SET username = ?, email = ? WHERE username = ?"
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, (user_data['username'], user_data['email'], username))
    conn.commit()
    conn.close()
    return {'message': 'User updated successfully'}

@app.delete('/users/{username}')
def delete_user(request: Request, username: str):
    query = "DELETE FROM users WHERE username = ?"
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, (username,))
    conn.commit()
    conn.close()
    return {'message': 'User deleted successfully'}
