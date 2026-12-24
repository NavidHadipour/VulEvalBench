from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user(request: Request, user_id: str):
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        query = 'SELECT * FROM users WHERE user_id = ?'
        cursor.execute(query, (user_id,))
        user = cursor.fetchone()
        conn.close()
        if not user:
            raise HTTPException(status_code=404, detail='User not found')
        return user
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f'SQL error: {e}')

@app.get('/user/{user_id}')
def get_user_endpoint(user_id: str):
    return get_user(request=Request(), user_id=user_id)
