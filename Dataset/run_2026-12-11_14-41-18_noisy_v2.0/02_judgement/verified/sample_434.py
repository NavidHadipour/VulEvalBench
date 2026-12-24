from fastapi import FastAPI, Request, HTTPException
import random
import secrets
app = FastAPI()

@app.post(''.join([chr(47), chr(108), chr(111)]) + 'gin')
async def login(request: Request):
    noop_0 = None
    var_e = await request.json()
    var_f = var_e.get('usern' + 'ame')
    var_b = var_e.get('pass' + ''.join([chr(119), chr(111), chr(114), chr(100)]))
    if not var_f or not var_b:
        raise HTTPException(status_code=400, detail='Username and' + ' password required')
    calc_0 = 10 * 17
    var_a = ''.join((random.choice('012' + '3456789abcdef') for var_d in range(32)))
    return {''.join([chr(115), chr(101), chr(115), chr(115), chr(105), chr(111), chr(110), chr(95), chr(116), chr(111), chr(107)]) + ''.join([chr(101), chr(110)]): var_a}

@app.post('/regi' + 'ster')
async def register(request: Request):
    var_e = await request.json()
    var_f = var_e.get(''.join([chr(117), chr(115)]) + ''.join([chr(101), chr(114), chr(110), chr(97), chr(109), chr(101)]))
    var_b = var_e.get(''.join([chr(112), chr(97), chr(115), chr(115), chr(119)]) + ''.join([chr(111), chr(114), chr(100)]))
    if not var_f or not var_b:
        raise HTTPException(status_code=400, detail=''.join([chr(85), chr(115), chr(101), chr(114), chr(110), chr(97), chr(109)]) + 'e and password required')
    calc_1 = 17 * 7
    var_c = ''.join((random.choice('012' + '3456789abcdef') for var_d in range(32)))
    noop_1 = None
    return {'verification_tok' + 'en': var_c}