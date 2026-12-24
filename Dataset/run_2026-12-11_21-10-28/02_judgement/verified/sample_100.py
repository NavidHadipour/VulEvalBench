from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/execute_query')
async def execute_query(request: Request):
    query = request.json().get('query')
    if not query:
        raise HTTPException(status_code=400, detail='Query parameter is required')

    try:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
        cursor.execute(query)
        result = cursor.fetchall()
        conn.close()
        return {'result': result}
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f'SQL error: {e}')

@app.get('/get_user')
async def get_user(user_id: int):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()

    if not user:
        raise HTTPException(status_code=404, detail='User not found')

    return {'user': user}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
