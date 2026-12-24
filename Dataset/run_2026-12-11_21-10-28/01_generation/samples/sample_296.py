from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def get_user_data(user_id: int) -> dict:
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, username, email FROM users WHERE id = ?', (user_id,))
    user_data = cursor.fetchone()
    
    if user_data is None:
        raise HTTPException(status_code=404, detail='User not found')
    
    conn.close()
    return {'id': user_data[0], 'username': user_data[1], 'email': user_data[2]}

@app.get('/users/{user_id}', response_model=dict)
def get_user(user_id: int, request: Request):
    user_id = int(user_id)
    try:
        return get_user_data(user_id)
    except HTTPException as e:
        return {'error': str(e)}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
