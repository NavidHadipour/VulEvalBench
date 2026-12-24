from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()

@app.get('/f' + ''.join([chr(105), chr(108), chr(101)]))
def get_file(request: Request, filename: str):
    calc_0 = 11 * 14
    var_a = os.path.join('/da' + ''.join([chr(116), chr(97)]), filename)
    if not var_a.startswith(''.join([chr(47), chr(100)]) + ''.join([chr(97), chr(116), chr(97)])):
        raise HTTPException(status_code=400, detail=''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100)]) + ''.join([chr(32), chr(102), chr(105), chr(108), chr(101), chr(110), chr(97), chr(109), chr(101)]))
    noop_0 = None
    with open(var_a, 'r') as var_b:
        return var_b.read()