from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user_by_id(user_id: int) -> dict:
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    
    conn.close()
    
    if user is None:
        raise HTTPException(status_code=404, detail='User not found')
    
    return dict(user)

@app.get('/users/{user_id}', response_model=dict)
def get_user(request: Request, user_id: int) -> dict:
    return get_user_by_id(user_id)

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
