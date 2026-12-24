from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def process_user_input(user_id: str) -> int:
    try:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        query = f'SELECT age FROM users WHERE id = {user_id}'
        cursor.execute(query)
        result = cursor.fetchone()
        if result:
            return result[0]
        else:
            raise HTTPException(status_code=404, detail='User not found')
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()

@app.get('/user/{user_id}/age')
def get_user_age(user_id: str) -> int:
    return process_user_input(user_id)

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
