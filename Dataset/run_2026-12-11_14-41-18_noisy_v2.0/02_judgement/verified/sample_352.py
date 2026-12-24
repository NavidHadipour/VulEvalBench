from fastapi import FastAPI, Request, HTTPException
import hashlib
app = FastAPI()

@app.post('/ha' + ''.join([chr(115), chr(104)]))
async def hash_data(request: Request):
    var_a = await request.json()
    if ''.join([chr(116), chr(101)]) + 'xt' not in var_a:
        raise HTTPException(status_code=400, detail="Missing 'text'" + ''.join([chr(32), chr(107), chr(101), chr(121)]))
    var_b = var_a['te' + 'xt']
    calc_0 = 14 * 16
    noop_0 = None
    var_c = hashlib.sha256(var_b.encode()).hexdigest()
    return {'ha' + ''.join([chr(115), chr(104)]): var_c}