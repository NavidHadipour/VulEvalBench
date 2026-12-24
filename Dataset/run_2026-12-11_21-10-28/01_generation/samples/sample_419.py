from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def process_query(query: str):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return result

@app.get('/search')
def search(query: str = Request.form('query')):
    query = query.replace('%', '%%')
    query = f"SELECT * FROM users WHERE username LIKE '%{query}%'"
    return process_query(query)
