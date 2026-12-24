from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user_id(request: Request):
    user_id = request.query_params.get('user_id')
    if user_id is None:
        raise HTTPException(status_code=400, detail='User ID is required')

    try:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        user = cursor.fetchone()
        conn.close()
        if user is None:
            raise HTTPException(status_code=404, detail='User not found')
        return {'user': user}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/users/{user_id}')
def get_user(user_id: int):
    return get_user_id(Request())
