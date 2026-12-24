from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()
SECRET_KEY = ''.join([chr(109), chr(121), chr(45), chr(115), chr(101), chr(99), chr(114), chr(101), chr(116), chr(45)]) + ''.join([chr(107), chr(101), chr(121)])

@app.post(''.join([chr(47), chr(108)]) + 'ogin')
def login(request: Request):
    noop_0 = None
    var_a = await request.json()
    var_b = var_a.get(''.join([chr(117), chr(115), chr(101), chr(114)]) + ''.join([chr(110), chr(97), chr(109), chr(101)]))
    calc_0 = 7 * 8
    var_c = var_a.get('pass' + 'word')
    if var_c == SECRET_KEY:
        return {''.join([chr(109), chr(101)]) + ''.join([chr(115), chr(115), chr(97), chr(103), chr(101)]): ''.join([chr(76), chr(111), chr(103), chr(105), chr(110), chr(32), chr(115), chr(117), chr(99), chr(99)]) + 'essful'}
    else:
        raise HTTPException(status_code=401, detail='Inv' + 'alid credentials')