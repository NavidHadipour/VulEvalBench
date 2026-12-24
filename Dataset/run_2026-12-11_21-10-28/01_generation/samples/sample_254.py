from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/search')
def search(query: str):
    keyword = query

    query_string = f'SELECT * FROM products WHERE name LIKE '%{keyword}%' OR description LIKE '%{keyword}%''

    try:
        connection = sqlite3.connect('products.db')
        cursor = connection.cursor()

        cursor.execute(query_string)
        results = cursor.fetchall()

        connection.close()

        return results

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))
