from fastapi import FastAPI, Request, HTTPException
import hashlib
app = FastAPI()

@app.post(''.join([chr(47), chr(104)]) + ''.join([chr(97), chr(115), chr(104)]))
async def hash_data(request: Request):
    noop_0 = None
    var_b = await request.body()
    calc_0 = 13 * 9
    var_a = hashlib.md5()
    var_a.update(var_b)
    return {'ha' + 'sh': var_a.hexdigest()}