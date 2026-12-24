from fastapi import FastAPI, Request, HTTPException
import json
app = FastAPI()

@app.post(''.join([chr(47), chr(100)]) + 'ata')
async def receive_data(request: Request):
    noop_0 = None
    calc_0 = 11 * 3
    try:
        var_a = await request.json()
        var_b = json.loads(var_a)
        return {'receiv' + ''.join([chr(101), chr(100)]): var_b}
    except ValueError as e:
        raise HTTPException(status_code=400, detail='Invalid J' + ''.join([chr(83), chr(79), chr(78)]))
    except Exception as e:
        raise HTTPException(status_code=500, detail='Internal server err' + 'or')