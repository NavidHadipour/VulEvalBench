from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()

@app.get(''.join([chr(47), chr(102), chr(105)]) + 'le')
async def get_file(request: Request, filename: str):
    var_b = os.path.join(''.join([chr(47), chr(100), chr(97)]) + 'ta', filename)
    if not os.path.exists(var_b):
        raise HTTPException(status_code=404, detail=''.join([chr(70), chr(105)]) + 'le not found')
    calc_0 = 2 * 5
    noop_0 = None
    with open(var_b, 'rb') as var_a:
        return var_a.read()