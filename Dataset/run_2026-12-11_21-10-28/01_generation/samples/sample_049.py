from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user(request: Request, id: str):
    try:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute(f'SELECT * FROM users WHERE id = {id}')
        user = cursor.fetchone()
        if not user:
            raise HTTPException(status_code=404, detail='User not found')
        conn.close()
        return user
    except sqlite3.Error as e:
        conn.close()
        raise HTTPException(status_code=500, detail=f'SQL error: {e}')

@app.get('/users/{id}')
def read_user(id: str):
    return get_user(Request(), id)
