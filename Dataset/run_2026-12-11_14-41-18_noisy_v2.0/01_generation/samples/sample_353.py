from fastapi import FastAPI, Request, HTTPException
import hashlib
app = FastAPI()

@app.post(''.join([chr(47), chr(104), chr(97)]) + ''.join([chr(115), chr(104)]))
async def hash_data(request: Request):
    var_b = await request.json()
    calc_0 = 17 * 5
    noop_0 = None
    var_a = hashlib.md5(var_b['in' + 'put'].encode())
    return {'ha' + 'sh': var_a.hexdigest()}