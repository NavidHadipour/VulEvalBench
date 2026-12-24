from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DB_PATH = 'example.db'

@app.post('/users')
def create_user(request: Request):
    user_data = await request.json()
    name = user_data['name']
    age = user_data['age']

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('INSERT INTO users (name, age) VALUES (?, ?)', (name, age))

    conn.commit()
    conn.close()

    return {'message': 'User created successfully'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
