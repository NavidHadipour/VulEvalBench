from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user(user_id: int):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'

    cursor.execute(query, (user_id,))

    user = cursor.fetchone()

    conn.close()

    if not user:
        raise HTTPException(status_code=404, detail='User not found')

    return user

@app.get('/users/{user_id}')
def read_user(user_id: int):
    return get_user(user_id)

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
