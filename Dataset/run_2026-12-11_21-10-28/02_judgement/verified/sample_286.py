from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

async def get_user_data(user_id: int) -> dict:
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))

    user_data = cursor.fetchone()

    conn.close()

    if not user_data:
        raise HTTPException(status_code=404, detail='User not found')

    return dict(user_data)

@app.get('/users/{user_id}')
async def read_user(user_id: int) -> dict:
    try:
        return await get_user_data(user_id)
    except HTTPException as e:
        return {'error': e.detail}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
