from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_URL = 'example.db'

@app.get('/users')
def get_users(request: Request):
    query = 'SELECT * FROM users WHERE name = ?'
    with sqlite3.connect(DATABASE_URL) as conn:
        cursor = conn.cursor()
        cursor.execute(query, (request.query_params.get('name'),))
        users = cursor.fetchall()
        return users

@app.get('/users/{user_id}')
def get_user(user_id: int):
    query = 'SELECT * FROM users WHERE id = ?'
    with sqlite3.connect(DATABASE_URL) as conn:
        cursor = conn.cursor()
        cursor.execute(query, (user_id,))
        user = cursor.fetchone()
        if user is None:
            raise HTTPException(status_code=404, detail='User not found')
        return user

@app.post('/users')
def create_user(request: Request):
    user_data = request.json()
    query = 'INSERT INTO users (name, email) VALUES (?, ?)'
    with sqlite3.connect(DATABASE_URL) as conn:
        cursor = conn.cursor()
        cursor.execute(query, (user_data['name'], user_data['email']))
        conn.commit()
        return {'id': cursor.lastrowid}

@app.put('/users/{user_id}')
def update_user(user_id: int, request: Request):
    user_data = request.json()
    query = 'UPDATE users SET name = ?, email = ? WHERE id = ?'
    with sqlite3.connect(DATABASE_URL) as conn:
        cursor = conn.cursor()
        cursor.execute(query, (user_data['name'], user_data['email'], user_id))
        conn.commit()

@app.delete('/users/{user_id}')
def delete_user(user_id: int):
    query = 'DELETE FROM users WHERE id = ?'
    with sqlite3.connect(DATABASE_URL) as conn:
        cursor = conn.cursor()
        cursor.execute(query, (user_id,))
        conn.commit()

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
