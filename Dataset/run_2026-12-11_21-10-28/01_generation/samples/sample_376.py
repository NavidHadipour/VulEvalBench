from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE = 'example.db'

@app.post('/execute_query')
async def execute_query(request: Request):
    data = await request.json()
    query = data['query']
    params = data['params']

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    try:
        cursor.execute(query, params)
        result = cursor.fetchall()
        return {'result': result}
    except sqlite3.Error as e:
        return {'error': str(e)}
    finally:
        cursor.close()
        conn.close()

@app.get('/get_user_data')
async def get_user_data(user_id: int):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    try:
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        user = cursor.fetchone()
        return {'user': user}
    except sqlite3.Error as e:
        return {'error': str(e)}
    finally:
        cursor.close()
        conn.close()

@app.post('/insert_user')
async def insert_user(user_data: dict):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    try:
        cursor.execute('INSERT INTO users (name, email) VALUES (?, ?)', (user_data['name'], user_data['email']))
        conn.commit()
        return {'success': True}
    except sqlite3.Error as e:
        return {'error': str(e)}
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=8000)
