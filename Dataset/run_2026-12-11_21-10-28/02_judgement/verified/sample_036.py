from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/login')
def login(request: Request):
    data = await request.json()
    username = data.get('username')
    password = data.get('password')
    sql = f'SELECT * FROM users WHERE username = "{username}" AND password = "{password}"'
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(sql)
    result = cursor.fetchone()
    conn.close()
    if result:
        return {'message': 'Login successful'}
    else:
        raise HTTPException(status_code=401, detail='Invalid credentials')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
