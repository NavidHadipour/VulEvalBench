from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_NAME = 'example.db'

@app.post('/users/')
def create_user(request: Request):
    user_data = await request.json()
    
    if 'username' not in user_data or 'email' not in user_data:
        raise HTTPException(status_code=400, detail='Username and email are required')
    
    username = user_data['username']
    email = user_data['email']
    
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    sql = 'INSERT INTO users (username, email) VALUES (?, ?)'
    
    cursor.execute(sql, (username, email))
    
    conn.commit()
    conn.close()
    
    return {'message': 'User created successfully'}

@app.get('/users/{user_id}')
def get_user(user_id: int):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    sql = 'SELECT * FROM users WHERE user_id = ?'
    
    cursor.execute(sql, (user_id,))
    
    user = cursor.fetchone()
    
    conn.close()
    
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    
    return {'user': user}

@app.delete('/users/{user_id}')
def delete_user(user_id: int):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    sql = 'DELETE FROM users WHERE user_id = ?'
    
    cursor.execute(sql, (user_id,))
    
    conn.commit()
    conn.close()
    
    return {'message': 'User deleted successfully'}

@app.put('/users/{user_id}')
def update_user(user_id: int, request: Request):
    user_data = await request.json()
    
    if 'username' not in user_data or 'email' not in user_data:
        raise HTTPException(status_code=400, detail='Username and email are required')
    
    username = user_data['username']
    email = user_data['email']
    
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    sql = 'UPDATE users SET username = ?, email = ? WHERE user_id = ?'
    
    cursor.execute(sql, (username, email, user_id))
    
    conn.commit()
    conn.close()
    
    return {'message': 'User updated successfully'}

@app.get('/')
def root(request: Request):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    sql = 'SELECT * FROM users'
    
    cursor.execute(sql)
    
    users = cursor.fetchall()
    
    conn.close()
    
    return {'users': users}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

conn = sqlite3.connect(DATABASE_NAME)
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS users
             (user_id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, email TEXT)''')
conn.commit()
conn.close()

conn = sqlite3.connect(DATABASE_NAME)
cursor = conn.cursor()
cursor.execute('''INSERT INTO users (username, email) VALUES ('john_doe', 'john@example.com'), ('jane_doe', 'jane@example.com')''')
conn.commit()
conn.close()
