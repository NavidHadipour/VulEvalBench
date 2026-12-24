from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def query_db(query: str):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return result

@app.post('/search')
def search(request: Request, query: str):
    try:
        query = query.replace(' ', '%20')
        result = query_db(query)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/health')
def health_check(request: Request):
    return {'status': 'ok'}
