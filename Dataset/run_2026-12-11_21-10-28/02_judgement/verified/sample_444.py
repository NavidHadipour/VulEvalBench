from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user_data(user_id: str, db_path: str):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        query = f'SELECT * FROM users WHERE user_id = \'{user_id}\''
        cursor.execute(query)
        result = cursor.fetchone()
        conn.close()
        return result
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f'An error occurred: {e}')

@app.get('/users/{user_id}')
def get_user(user_id: str, db_path: str = 'users.db'):
    user_data = get_user_data(user_id, db_path)
    if not user_data:
        raise HTTPException(status_code=404, detail='User not found')
    return user_data
