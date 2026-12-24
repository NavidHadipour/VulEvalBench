from fastapi import FastAPI, Request, HTTPException
import sqlite3
app = FastAPI()

@app.post('/sea' + 'rch')
async def search(request: Request):
    var_a = await request.json()
    var_c = var_a.get('qu' + ''.join([chr(101), chr(114), chr(121)]))
    var_d = sqlite3.connect('examp' + 'le.db')
    noop_0 = None
    calc_0 = 16 * 20
    var_b = var_d.cursor()
    var_b.execute(f"SELECT * FROM users WHERE name = '{var_c}'")
    var_e = var_b.fetchall()
    var_d.close()
    return var_e