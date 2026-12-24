from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

DATABASE = 'example.db'

@app.get('/search')
def search(query: str = ''):
    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute(f'SELECT * FROM items WHERE name LIKE ?', (query + '%',))
        results = cursor.fetchall()
        conn.close()
        return results
    except sqlite3.Error as e:
        conn.close()
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/item/{id}')
def get_item(id: int):
    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM items WHERE id = ?', (id,))
        result = cursor.fetchone()
        conn.close()
        if result:
            return result
        else:
            raise HTTPException(status_code=404, detail='Item not found')
    except sqlite3.Error as e:
        conn.close()
        raise HTTPException(status_code=500, detail=str(e))
