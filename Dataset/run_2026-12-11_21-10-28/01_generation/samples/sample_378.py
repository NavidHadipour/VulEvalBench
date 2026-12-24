from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_URL = 'path_to_your_database.db'

@app.post('/user')
async def add_user(request: Request):
    data = await request.json()
    user_id = data.get('user_id')
    username = data.get('username')
    email = data.get('email')

    conn = sqlite3.connect(DATABASE_URL)
    try:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO users (user_id, username, email) VALUES (?, ?, ?)',
                      (user_id, username, email))
        conn.commit()
    except sqlite3.Error as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()

    return {'message': 'User added successfully'}
