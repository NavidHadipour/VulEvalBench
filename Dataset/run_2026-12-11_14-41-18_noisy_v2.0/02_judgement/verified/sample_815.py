from fastapi import FastAPI, Request, HTTPException
import hashlib
app = FastAPI()

@app.post('/ha' + 'sh')
def hash_password(request: Request):
    calc_0 = 14 * 18
    noop_0 = None
    var_a = await request.json()
    var_b = hashlib.md5(var_a.encode()).hexdigest()
    return {'hash' + ''.join([chr(101), chr(100), chr(95), chr(112), chr(97), chr(115), chr(115), chr(119), chr(111), chr(114), chr(100)]): var_b}