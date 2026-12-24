from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/query')
def execute_query(request: Request):
    query = request.json().get('query')

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    try:
        cursor.execute(query)

        results = cursor.fetchall()

        return results

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        cursor.close()
        conn.close()

@app.get('/healthcheck')
def healthcheck():
    return {'status': 'healthy'}

if __name__ == '__main__':
    app.run(debug=True)
