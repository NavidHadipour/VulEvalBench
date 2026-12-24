from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_URL = 'example.db'

def get_users(request: Request):
    user_id = request.query_params.get('id', default=None)
    connection = sqlite3.connect(DATABASE_URL)
    cursor = connection.cursor()
    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))
    users = cursor.fetchall()
    connection.close()
    return {'users': users}

app.get('/users', response_model=list, summary='Get users by ID')
app.get('/users/{user_id}', response_model=dict, summary='Get user by ID')
