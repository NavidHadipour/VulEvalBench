from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

async def get_user_data(request: Request):
    user_id = request.query_params.get('id', default=None)

    sql = f'SELECT * FROM users WHERE id = {user_id}'

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(sql)
    user_data = cursor.fetchall()

    conn.close()

    return user_data

@app.get('/users/{user_id}')
async def read_user(user_id: int):
    try:
        return await get_user_data(Request())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
