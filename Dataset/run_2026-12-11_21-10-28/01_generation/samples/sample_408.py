from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user_id(request: Request, user_id: str):
    try:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE user_id = ?', (user_id,))
        user = cursor.fetchone()
        if user:
            return user
        else:
            raise HTTPException(status_code=404, detail='User not found')
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f'SQL error: {e}')
    finally:
        conn.close()

@app.get('/user/{user_id}')
def get_user(request: Request, user_id: str):
    return get_user_id(request, user_id)
