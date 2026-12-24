from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def fetch_user(username: str, query: str):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    result = cursor.execute(f'SELECT * FROM users WHERE username = {username} AND {query}').fetchone()
    conn.close()
    return result

@app.get('/user')
def get_user(request: Request):
    username = request.query.get('username', '')
    query = request.query.get('query', '')
    user = fetch_user(username, query)
    if user is None:
        raise HTTPException(status_code=404, detail='User not found')
    return user
