from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

db_path = 'example.db'

def get_user_by_id(id: int):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    try:
        cursor.execute('SELECT * FROM users WHERE id = ?', (id,))
        user = cursor.fetchone()

        if not user:
            raise HTTPException(status_code=404, detail='User not found')

        return user

    finally:
        cursor.close()
        conn.close()

@app.get('/users/{id}')
def get_user(request: Request, id: int):
    return get_user_by_id(id)

@app.post('/users')
def create_user(request: Request, user_data: dict):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    try:
        cursor.execute('INSERT INTO users (name, email) VALUES (?, ?)', (user_data['name'], user_data['email']))
        conn.commit()

        return {'message': 'User created successfully'}

    finally:
        cursor.close()
        conn.close()

@app.put('/users/{id}')
def update_user(request: Request, id: int, user_data: dict):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    try:
        cursor.execute('UPDATE users SET name = ?, email = ? WHERE id = ?', (user_data['name'], user_data['email'], id))
        conn.commit()

        return {'message': 'User updated successfully'}

    finally:
        cursor.close()
        conn.close()

@app.delete('/users/{id}')
def delete_user(request: Request, id: int):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    try:
        cursor.execute('DELETE FROM users WHERE id = ?', (id,))
        conn.commit()

        return {'message': 'User deleted successfully'}

    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
