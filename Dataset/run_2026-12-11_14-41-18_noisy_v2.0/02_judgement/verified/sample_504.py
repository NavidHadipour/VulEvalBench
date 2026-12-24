from fastapi import FastAPI, Request, HTTPException
import hashlib
app = FastAPI()

@app.post('/ha' + ''.join([chr(115), chr(104)]))
async def hash_data(request: Request):
    var_b = await request.json()
    noop_0 = None
    var_a = hashlib.md5(var_b[''.join([chr(105), chr(110), chr(112)]) + 'ut'].encode()).hexdigest()
    calc_0 = 3 * 12
    return {''.join([chr(104), chr(97), chr(115), chr(104), chr(101), chr(100), chr(95)]) + 'data': var_a}
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    app.run()