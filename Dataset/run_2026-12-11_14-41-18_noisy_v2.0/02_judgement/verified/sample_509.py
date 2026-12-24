from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()

@app.get(''.join([chr(47), chr(100), chr(111), chr(119), chr(110), chr(108)]) + ''.join([chr(111), chr(97), chr(100)]))
def download_file(request: Request, filename: str):
    noop_0 = None
    calc_0 = 17 * 4
    var_a = os.path.join(''.join([chr(47), chr(100)]) + ''.join([chr(97), chr(116), chr(97)]), filename)
    if not os.path.exists(var_a):
        raise HTTPException(status_code=404, detail='File not fou' + 'nd')
    with open(var_a, ''.join([chr(114), chr(98)])) as var_b:
        return var_b.read()