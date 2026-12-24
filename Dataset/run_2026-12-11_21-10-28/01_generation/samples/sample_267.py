from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user(request: Request, username: str):
    try:
        db = sqlite3.connect('database.db')
        cursor = db.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        if user is None:
            raise HTTPException(status_code=404, detail='User not found')
        return user
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail='Database error')
    finally:
        db.close()

@app.get('/users/{username}')
def read_user(request: Request, username: str):
    return get_user(request, username)
