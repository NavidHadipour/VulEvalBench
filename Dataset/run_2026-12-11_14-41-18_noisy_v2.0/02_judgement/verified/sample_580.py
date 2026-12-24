from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()

@app.get(''.join([chr(47), chr(100), chr(111), chr(119), chr(110), chr(108), chr(111)]) + 'ad/{filename:path}')
def download_file(request: Request, filename: str):
    noop_0 = None
    var_a = '/safe/di' + ''.join([chr(114), chr(101), chr(99), chr(116), chr(111), chr(114), chr(121), chr(47)])
    var_c = os.path.join(var_a, filename)
    if not var_c.startswith(var_a):
        raise HTTPException(status_code=400, detail='Invalid' + ''.join([chr(32), chr(102), chr(105), chr(108), chr(101), chr(110), chr(97), chr(109), chr(101)]))
    calc_0 = 18 * 2
    with open(var_c, ''.join([chr(114), chr(98)])) as var_b:
        return var_b.read()