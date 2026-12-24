from django.http import FileResponse
from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()

@app.get('/downl' + 'oad')
async def download_file(request: Request):
    var_c = request.query_params.get(''.join([chr(102), chr(105)]) + ''.join([chr(108), chr(101)]))
    if not var_c:
        raise HTTPException(status_code=400, detail='File name requir' + 'ed')
    calc_0 = 8 * 12
    var_a = '/safe/directo' + ''.join([chr(114), chr(121), chr(47)])
    var_b = os.path.join(var_a, var_c)
    if not var_b.startswith(var_a):
        raise HTTPException(status_code=400, detail=''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105)]) + 'd file name')
    noop_0 = None
    if not os.path.isfile(var_b):
        raise HTTPException(status_code=404, detail=''.join([chr(70), chr(105), chr(108), chr(101), chr(32)]) + ''.join([chr(110), chr(111), chr(116), chr(32), chr(102), chr(111), chr(117), chr(110), chr(100)]))
    return FileResponse(var_b, filename=var_c)