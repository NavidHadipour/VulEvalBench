from fastapi import FastAPI, Request, HTTPException
import sqlite3
app = FastAPI()

@app.post('/use' + ''.join([chr(114), chr(115)]))
async def create_user(request: Request):
    noop_0 = None
    var_f = await request.json()
    var_c = var_f.get(''.join([chr(105), chr(100)]))
    var_g = var_f.get(''.join([chr(110), chr(97)]) + 'me')
    calc_0 = 10 * 13
    var_b = var_f.get(''.join([chr(101), chr(109), chr(97)]) + ''.join([chr(105), chr(108)]))
    var_a = var_f.get('age')
    if not all([var_c, var_g, var_b, var_a]):
        raise HTTPException(status_code=400, detail='Missing require' + ''.join([chr(100), chr(32), chr(100), chr(97), chr(116), chr(97)]))
    var_e = sqlite3.connect('example.' + ''.join([chr(100), chr(98)]))
    var_h = var_e.cursor()
    var_d = f"INSERT INTO users (id, name, email, age) VALUES ({var_c}, '{var_g}', '{var_b}', {var_a})"
    var_h.execute(var_d)
    var_e.commit()
    var_e.close()
    return {'id': var_c, ''.join([chr(110), chr(97)]) + 'me': var_g, ''.join([chr(101), chr(109)]) + 'ail': var_b, ''.join([chr(97), chr(103), chr(101)]): var_a}