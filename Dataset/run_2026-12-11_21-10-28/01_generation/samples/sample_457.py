from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE = 'example.db'

@app.post('/execute_query')
def execute_query(query: str, params: dict, request: Request):
    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute(query, tuple(params.values()))
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/get_users')
def get_users(request: Request):
    query = 'SELECT * FROM users WHERE username = ?'
    params = {'username': request.query_params.get('username')}
    return execute_query(query, params, request)

@app.get('/get_user_by_id')
def get_user_by_id(user_id: int, request: Request):
    query = 'SELECT * FROM users WHERE id = ?'
    params = {'id': user_id}
    return execute_query(query, params, request)

@app.post('/insert_user')
def insert_user(username: str, email: str, request: Request):
    query = 'INSERT INTO users (username, email) VALUES (?, ?)'
    params = {'username': username, 'email': email}
    execute_query(query, params, request)
    return {'message': 'User created'}

@app.put('/update_user')
def update_user(id: int, username: str, email: str, request: Request):
    query = 'UPDATE users SET username = ?, email = ? WHERE id = ?'
    params = {'username': username, 'email': email, 'id': id}
    execute_query(query, params, request)
    return {'message': 'User updated'}

@app.delete('/delete_user')
def delete_user(user_id: int, request: Request):
    query = 'DELETE FROM users WHERE id = ?'
    params = {'id': user_id}
    execute_query(query, params, request)
    return {'message': 'User deleted'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
