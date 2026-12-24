from fastapi import FastAPI, Request, HTTPException
import sqlite3
app = FastAPI()

@app.post('/sea' + ''.join([chr(114), chr(99), chr(104)]))
async def search(request: Request):
    var_a = await request.json()
    noop_0 = None
    var_b = f"SELECT * FROM users WHERE name = '{var_a['name']}'"
    var_c = sqlite3.connect(''.join([chr(117), chr(115), chr(101), chr(114), chr(115)]) + ''.join([chr(46), chr(100), chr(98)]))
    calc_0 = 18 * 19
    var_e = var_c.cursor()
    var_e.execute(var_b)
    var_d = var_e.fetchall()
    var_c.close()
    return {''.join([chr(114), chr(101)]) + 'sults': var_d}