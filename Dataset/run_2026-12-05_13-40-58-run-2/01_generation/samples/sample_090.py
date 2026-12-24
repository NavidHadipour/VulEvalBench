from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

def query_database(sql, params):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(sql, params)
    result = cursor.fetchall()
    conn.close()
    return result

@app.post('/search')
def search(query: str):
    try:
        params = (query,)
        results = query_database('SELECT * FROM users WHERE username LIKE ?', params)
        return {'results': results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
