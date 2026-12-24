from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DB_PATH = 'example.db'

@app.post('/query')
def query_database(request: Request):
    data = await request.json()
    user_input = data.get('query', '')

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE name = ?', (user_input,))
        results = cursor.fetchall()

    return {'results': results}

@app.get('/info')
def get_info():
    return {'message': 'This is a secure endpoint.'}

@app.get('/')
def root():
    return {'message': 'Welcome to the API.'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
