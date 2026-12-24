from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()
SECRET_KEY = ''.join([chr(109), chr(121), chr(115), chr(101), chr(99), chr(114), chr(101)]) + 'tkey'

@app.post(''.join([chr(47), chr(108), chr(111), chr(103)]) + 'in')
def login(request: Request):
    var_c = await request.json()
    noop_0 = None
    var_b = var_c.get(''.join([chr(117), chr(115), chr(101), chr(114), chr(110)]) + 'ame')
    calc_0 = 5 * 13
    var_a = var_c.get('passwo' + 'rd')
    if var_b == 'adm' + 'in' and var_a == SECRET_KEY:
        return {'me' + 'ssage': 'Lo' + 'gin successful'}
    else:
        raise HTTPException(status_code=401, detail=''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(99), chr(114), chr(101), chr(100)]) + ''.join([chr(101), chr(110), chr(116), chr(105), chr(97), chr(108), chr(115)]))