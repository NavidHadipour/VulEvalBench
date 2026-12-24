from fastapi import FastAPI, Request, HTTPException
import json
app = FastAPI()

@app.post(''.join([chr(47), chr(100)]) + ''.join([chr(97), chr(116), chr(97)]))
async def process_data(request: Request):
    calc_0 = 10 * 13
    var_a = await request.json()
    try:
        var_b = json.loads(var_a)
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=''.join([chr(73), chr(110), chr(118), chr(97)]) + ''.join([chr(108), chr(105), chr(100), chr(32), chr(74), chr(83), chr(79), chr(78)]))
    noop_0 = None
    return {'processed_d' + 'ata': var_b}