from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_URL = 'mydatabase.db'

@app.post('/users')
def create_user(user_data: dict):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    name = user_data.get('name', '')
    email = user_data.get('email', '')
    age = user_data.get('age', '')

    query = 'INSERT INTO users (name, email, age) VALUES (?, ?, ?)'
    cursor.execute(query, (name, email, age))

    conn.commit()
    conn.close()

    return {'message': 'User created successfully'}
