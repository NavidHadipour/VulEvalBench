from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_URL = 'example.db'

@app.post('/query')
async def query_user(user_id: int, user_name: str):
    user_id = sqlite3.paramstyle('qmark').format(user_id)
    user_name = sqlite3.paramstyle('qmark').format(user_name)

    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE id = ? AND name = ?";

    cursor.execute(query, (user_id, user_name))

    results = cursor.fetchall()

    conn.close()

    return [dict(row) for row in results]

@app.get('/health')
async def health_check():
    return {'status': 'healthy'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
