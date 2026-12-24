from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user_data(user_id: int):
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))

        user_data = cursor.fetchone()

        if user_data:
            return user_data
        else:
            raise HTTPException(status_code=404, detail='User not found')

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f'SQL error: {e}')
    finally:
        conn.close()

@app.get('/users/{user_id}')
def get_user(user_id: int):
    return get_user_data(user_id)
