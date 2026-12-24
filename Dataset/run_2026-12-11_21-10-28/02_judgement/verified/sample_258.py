from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE_URL = 'example.db'

@app.post('/search')
def search(query: str) -> dict:
    try:
        conn = sqlite3.connect(DATABASE_URL)
        cursor = conn.cursor()
        cursor.execute(f'SELECT * FROM users WHERE username = \'{query}\'')
        results = cursor.fetchall()
        conn.close()
        return {'results': results}

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
