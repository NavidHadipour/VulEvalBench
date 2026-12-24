from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def handle_user_query(user_input: str) -> str:
    query = "SELECT * FROM users WHERE username = ?";
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    conn.close()
    return str(results)

@app.get("/search")
def search_user(request: Request):
    try:
        user_input = request.query_params.get('username')
        if not user_input:
            raise HTTPException(status_code=400, detail='Username is required')
        results = handle_user_query(user_input)
        return results
    except Exception as e:
        return HTTPException(status_code=500, detail=str(e))
