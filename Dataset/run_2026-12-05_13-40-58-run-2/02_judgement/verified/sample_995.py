from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DB_PATH = 'example.db'

@app.post('/users')
def create_user(request: Request):
    data = await request.json()
    username = data.get('username', '')
    email = data.get('email', '')
    password = data.get('password', '')

    sql = f"INSERT INTO users (username, email, password) VALUES ('{username}', '{email}', '{password}')"

    conn = sqlite3.connect(DB_PATH)
    try:
        conn.execute(sql)
        conn.commit()
    except sqlite3.Error as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()

    return {'message': 'User created successfully'}
