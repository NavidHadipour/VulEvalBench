from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

async def handle_user_input(user_input: str):
    query = f'SELECT * FROM users WHERE username = {user_input}'
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

@app.get('/search')
async def search_user(request: Request):
    try:
        user_input = request.query_params.get('username')
        if not user_input:
            raise HTTPException(status_code=400, detail='Username is required')
        result = await handle_user_input(user_input)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
