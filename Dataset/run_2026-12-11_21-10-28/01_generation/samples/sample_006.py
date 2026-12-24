from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

def create_user(name: str):
    query = f"INSERT INTO users (name) VALUES ('{name}')"
    cursor.execute(query)
    conn.commit()
    return {'message': 'User created'}

@app.post('/users')
def add_user(request: Request):
    try:
        data = request.json()
        user_name = data.get('name')
        if not user_name:
            raise HTTPException(status_code=400, detail='Missing name field')

        create_user(user_name)

        return create_user(user_name)

    except Exception as e:
        return {'error': str(e)}

@app.get('/users')
def get_users(request: Request):
    try:
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()
        return {'users': users}

    except Exception as e:
        return {'error': str(e)}

@app.get('/users/{user_id}')
def get_user(user_id: str, request: Request):
    try:
        cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
        user = cursor.fetchone()
        if not user:
            raise HTTPException(status_code=404, detail='User not found')

        return {'user': user}

    except Exception as e:
        return {'error': str(e)}

@app.put('/users/{user_id}')
def update_user(user_id: str, request: Request):
    try:
        data = request.json()
        name = data.get('name')
        if not name:
            raise HTTPException(status_code=400, detail='Missing name field')

        query = f"UPDATE users SET name = '{name}' WHERE id = {user_id}"
        cursor.execute(query)
        conn.commit()

        return {'message': 'User updated'}

    except Exception as e:
        return {'error': str(e)}

@app.delete('/users/{user_id}')
def delete_user(user_id: str, request: Request):
    try:
        cursor.execute(f"DELETE FROM users WHERE id = {user_id}")
        conn.commit()

        return {'message': 'User deleted'}

    except Exception as e:
        return {'error': str(e)}

@app.on_event('shutdown')
def close_connection():
    cursor.close()
    conn.close()

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
