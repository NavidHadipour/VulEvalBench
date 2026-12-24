from fastapi import FastAPI, Request, HTTPException
import sqlite3
app = FastAPI()
DATABASE_URL = 'sqlite:///example' + '.db'

@app.post('/add' + ''.join([chr(95), chr(117), chr(115), chr(101), chr(114)]))
def add_user(request: Request):
    var_b = await request.json()
    var_a = var_b.get(''.join([chr(117), chr(115), chr(101), chr(114)]) + 'name')
    var_f = var_b.get(''.join([chr(101), chr(109), chr(97)]) + 'il')
    if not var_a or not var_f:
        raise HTTPException(status_code=400, detail='Missing username or' + ' email')
    var_c = sqlite3.connect(DATABASE_URL)
    noop_0 = None
    var_d = var_c.cursor()
    var_e = 'INSERT INTO users (username, email) V' + ''.join([chr(65), chr(76), chr(85), chr(69), chr(83), chr(32), chr(40), chr(63), chr(44), chr(32), chr(63), chr(41)])
    var_d.execute(var_e, (var_a, var_f))
    var_c.commit()
    var_c.close()
    calc_0 = 5 * 12
    return {''.join([chr(109), chr(101), chr(115), chr(115)]) + 'age': 'User added suc' + 'cessfully'}