from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DB_NAME = 'example.db'

def get_user_data(user_id: int):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))
    user_data = cursor.fetchone()
    conn.close()
    return user_data

@app.get('/user/{user_id}')
def get_user(user_id: int, request: Request):
    user_data = get_user_data(user_id)
    if user_data is None:
        raise HTTPException(status_code=404, detail='User not found')
    return user_data

@app.post('/user')
def create_user(request: Request):
    user_data = request.json()
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    query = 'INSERT INTO users (name, age) VALUES (?, ?)'
    cursor.execute(query, (user_data['name'], user_data['age']))
    conn.commit()
    conn.close()
    return {'id': cursor.lastrowid}

@app.put('/user/{user_id}')
def update_user(user_id: int, request: Request):
    user_data = request.json()
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    query = 'UPDATE users SET name = ?, age = ? WHERE id = ?'
    cursor.execute(query, (user_data['name'], user_data['age'], user_id))
    conn.commit()
    conn.close()
    return {'message': 'User updated'}

@app.delete('/user/{user_id}')
def delete_user(user_id: int):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    query = 'DELETE FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))
    conn.commit()
    conn.close()
    return {'message': 'User deleted'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
