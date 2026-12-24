from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def query_database(query: str, params: tuple):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results

@app.post('/search')
def search(query: str):
    try:
        input = 'input'
        sql_query = f'SELECT * FROM users WHERE username = {input}'
        results = query_database(sql_query, (input,))
        return {'results': results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
