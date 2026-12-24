from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user_details(request: Request, username: str):
    try:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()

        query = f'SELECT * FROM users WHERE username = "{username}"'

        cursor.execute(query)
        user = cursor.fetchone()

        if user:
            return {'name': user[0], 'email': user[1]}
        else:
            raise HTTPException(status_code=404, detail='User not found')

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f'SQL error: {e}')

    finally:
        conn.close()

@app.get('/users/{username}')
def user_details(request: Request, username: str):
    return get_user_details(request, username)

@app.get('/')
def root(request: Request):
    return {'message': 'Hello, World!'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
