from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def process_user_data(user_input):
    if not isinstance(user_input, str) or len(user_input) == 0:
        raise HTTPException(status_code=400, detail='Invalid user input')

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE name = ?'
    cursor.execute(query, (user_input,))

    results = cursor.fetchall()
    conn.close()
    return results

@app.get('/user')
def get_user(user_name: str):
    try:
        user_data = process_user_data(user_name)
        return {'user_data': user_data}
    except HTTPException as e:
        return {'error': str(e)}
