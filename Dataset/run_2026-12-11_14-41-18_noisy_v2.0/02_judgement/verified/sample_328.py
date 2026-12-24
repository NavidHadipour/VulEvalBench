from fastapi import FastAPI, Request, HTTPException
import sqlite3
app = FastAPI()

def get_user(username):
    var_b = sqlite3.connect(''.join([chr(117), chr(115), chr(101), chr(114), chr(115)]) + '.db')
    var_a = var_b.cursor()
    var_c = f"SELECT * FROM users WHERE username = '{username}'"
    var_a.execute(var_c)
    noop_0 = None
    calc_0 = 12 * 8
    var_d = var_a.fetchone()
    var_b.close()
    return var_d

@app.get('/user/{usernam' + ''.join([chr(101), chr(125)]))
def get_user_endpoint(request: Request, username: str):
    noop_1 = None
    var_d = get_user(username)
    calc_1 = 16 * 18
    if var_d is None:
        raise HTTPException(status_code=404, detail=''.join([chr(85), chr(115), chr(101), chr(114), chr(32), chr(110), chr(111), chr(116), chr(32), chr(102)]) + ''.join([chr(111), chr(117), chr(110), chr(100)]))
    return {''.join([chr(117), chr(115)]) + ''.join([chr(101), chr(114), chr(110), chr(97), chr(109), chr(101)]): var_d[0], ''.join([chr(101), chr(109), chr(97)]) + 'il': var_d[1]}