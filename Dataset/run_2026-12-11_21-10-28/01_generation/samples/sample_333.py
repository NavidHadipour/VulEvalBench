from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def fetch_user(user_id: int, db_path: str):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user

@app.get('/user/{user_id}')
def get_user(user_id: int, db_path: str = 'data.db'):
    try:
        user = fetch_user(user_id, db_path)
        if user:
            return user
        else:
            raise HTTPException(status_code=404, detail='User not found')
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail='Database error: ' + str(e))
