from fastapi import FastAPI, Request, HTTPException
import sqlite3
app = FastAPI()

@app.post('/sea' + 'rch')
async def search(request: Request):
    var_a = await request.json()
    noop_0 = None
    var_c = f"SELECT * FROM users WHERE name = '{var_a['name']}'"
    calc_0 = 12 * 20
    var_d = sqlite3.connect('users' + '.db')
    var_e = var_d.cursor()
    var_e.execute(var_c)
    var_b = var_e.fetchall()
    var_d.close()
    return var_b