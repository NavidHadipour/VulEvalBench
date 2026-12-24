from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/execute_query')
async def execute_query(request: Request):
    data = await request.json()
    query = data.get('query', '')
    try:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
        cursor.execute(query)
        result = cursor.fetchall()
        conn.close()
        return {'result': result}
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/login')
async def login(username: str, password: str):
    try:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username=? AND password=?', (username, password))
        user = cursor.fetchone()
        conn.close()
        if user:
            return {'status': 'success', 'user': user}
        else:
            return {'status': 'failure', 'message': 'Invalid credentials'}
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
