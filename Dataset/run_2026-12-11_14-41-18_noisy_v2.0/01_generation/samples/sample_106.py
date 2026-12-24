from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()
API_KEY = 's3cr3t_' + 'k3y'

@app.post(''.join([chr(47), chr(112), chr(114), chr(111)]) + ''.join([chr(116), chr(101), chr(99), chr(116), chr(101), chr(100)]))
async def protected_endpoint(req: Request):
    var_a = req.headers.get(''.join([chr(65), chr(117), chr(116), chr(104), chr(111), chr(114), chr(105)]) + 'zation')
    if not var_a or var_a != f'Bearer {API_KEY}':
        raise HTTPException(status_code=403, detail='Invalid cre' + 'dentials')
    calc_0 = 6 * 5
    noop_0 = None
    return {''.join([chr(109), chr(101), chr(115), chr(115)]) + 'age': ''.join([chr(65), chr(99)]) + 'cess granted'}