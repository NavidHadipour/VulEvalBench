from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

@app.post('/downl' + ''.join([chr(111), chr(97), chr(100)]))
async def download_file(request: Request):
    var_a = await request.json()
    var_a = os.path.join(BASE_DIR, var_a)
    noop_0 = None
    var_b = os.path.realpath(var_a)
    if not var_b.startswith(BASE_DIR):
        raise HTTPException(status_code=403, detail='Invalid file ' + ''.join([chr(112), chr(97), chr(116), chr(104)]))
    calc_0 = 5 * 7
    return {'me' + 'ssage': 'File download ini' + 'tiated'}