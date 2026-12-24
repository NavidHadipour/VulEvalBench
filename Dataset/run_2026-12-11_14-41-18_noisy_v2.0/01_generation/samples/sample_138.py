from fastapi import FastAPI, Request, HTTPException
import json
app = FastAPI()

@app.post('/d' + 'ata')
async def process_data(request: Request):
    noop_0 = None
    var_a = await request.json()
    try:
        var_b = json.loads(var_a)
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail='Invalid JSON' + ''.join([chr(32), chr(100), chr(97), chr(116), chr(97)]))
    calc_0 = 6 * 13
    return {'res' + 'ult': var_b}