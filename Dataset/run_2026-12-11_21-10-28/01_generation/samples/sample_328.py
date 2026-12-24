from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE = 'database.db'

@app.post('/query')
def execute_query(request: Request):
    data = await request.json()

    query = 'SELECT * FROM users WHERE username = ? AND password = ?'
    params = (data['username'], data['password'])

    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute(query, params)
        result = cursor.fetchall()
        conn.close()
        return {'result': result}

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f'An error occurred: {e}')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
