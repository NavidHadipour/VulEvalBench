from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

async def handle_user_data(user_id: int, user_name: str):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ? AND name = ?'

    cursor.execute(query, (user_id, user_name))

    result = cursor.fetchone()

    if result is None:
        raise HTTPException(status_code=404, detail='User not found')

    conn.close()

    return result

@app.get('/users/{user_id}/{user_name}')
async def get_user(user_id: int, user_name: str):
    try:
        return await handle_user_data(user_id, user_name)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
