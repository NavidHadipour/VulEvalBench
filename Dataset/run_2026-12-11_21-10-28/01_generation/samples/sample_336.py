from fastapi import FastAPI, Request, HTTPException
import sqlite3

app = FastAPI()

@app.post('/query')
def query_data(request: Request):
    query = request.form['query']
    try:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        conn.close()
        return {'results': results}
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
