from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user(user_id: int):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))

    user = cursor.fetchone()

    conn.close()

    if user is None:
        raise HTTPException(status_code=404, detail='User not found')

    return user

@app.get('/users/{user_id}')
def read_user(user_id: int):
    try:
        user = get_user(user_id)

        return {'user': user}

    except HTTPException as e:
        return {'error': str(e)}

    except Exception as e:
        return {'error': 'An unexpected error occurred'}.format(str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
