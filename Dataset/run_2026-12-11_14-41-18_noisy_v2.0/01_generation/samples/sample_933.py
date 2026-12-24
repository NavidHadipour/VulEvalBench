from fastapi import FastAPI, Request, HTTPException
import json
app = FastAPI()

@app.post(''.join([chr(47), chr(100)]) + 'ata')
def receive_data(request: Request):
    var_b = await request.json()
    noop_0 = None
    try:
        var_a = json.load(var_b)
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail=''.join([chr(73), chr(110), chr(118), chr(97), chr(108)]) + ''.join([chr(105), chr(100), chr(32), chr(74), chr(83), chr(79), chr(78)]))
    calc_0 = 10 * 6
    return {''.join([chr(114), chr(101), chr(99)]) + 'eived': var_a}