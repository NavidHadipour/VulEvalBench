from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user(request: Request):
    username = request.query_params.get('username', '')

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username = '{username}'"

    cursor.execute(query)

    result = cursor.fetchone()

    conn.close()

    if result:
        return result
    else:
        raise HTTPException(status_code=404, detail='User not found')
