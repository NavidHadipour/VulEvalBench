from fastapi import FastAPI, Request, HTTPException
import pickle
import json
app = FastAPI()

@app.post(''.join([chr(47), chr(100), chr(101), chr(115), chr(101), chr(114)]) + ''.join([chr(105), chr(97), chr(108), chr(105), chr(122), chr(101)]))
async def deserialize(data: Request):
    var_a = await data.json()
    if ''.join([chr(100), chr(97)]) + ''.join([chr(116), chr(97)]) not in var_a:
        raise HTTPException(status_code=400, detail='Mis' + 'sing data field')
    calc_0 = 4 * 14
    noop_0 = None
    try:
        var_b = pickle.loads(var_a[''.join([chr(100), chr(97)]) + 'ta'])
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Inval' + ''.join([chr(105), chr(100), chr(32), chr(100), chr(97), chr(116), chr(97)]))
    return var_b