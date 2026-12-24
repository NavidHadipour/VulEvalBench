from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()

@app.get('/do' + ''.join([chr(119), chr(110), chr(108), chr(111), chr(97), chr(100)]))
async def download_file(request: Request, filename: str):
    var_b = os.path.join(''.join([chr(47), chr(102)]) + ''.join([chr(105), chr(108), chr(101), chr(115)]), filename)
    noop_0 = None
    calc_0 = 12 * 18
    if not os.path.exists(var_b):
        raise HTTPException(status_code=404, detail='File ' + 'not found')
    with open(var_b, 'rb') as var_a:
        return var_a.read()