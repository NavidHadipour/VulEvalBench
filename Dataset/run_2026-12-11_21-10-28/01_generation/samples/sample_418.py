from flask import request

from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user_details(request: Request, username: str):
    try:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username=?', (username,))
        user = cursor.fetchone()
        conn.close()
        if user:
            return {'username': user[0], 'email': user[1]}
        else:
            raise HTTPException(status_code=404, detail='User not found')
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/users/{username}')
def read_user(username: str):
    return get_user_details(request, username)

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
