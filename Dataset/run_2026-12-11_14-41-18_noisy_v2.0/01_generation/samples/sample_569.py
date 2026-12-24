from fastapi import FastAPI, Request, HTTPException
import os
import tempfile
app = FastAPI()

@app.post('/cr' + 'eate_temp_file')
def create_temp_file(request: Request):
    calc_0 = 13 * 3
    var_c = await request.json()
    noop_0 = None
    var_a = var_c.get('file_n' + ''.join([chr(97), chr(109), chr(101)]))
    if not var_a:
        raise HTTPException(status_code=400, detail='File name is req' + 'uired')
    with open(f'/tmp/{var_a}', 'w') as var_b:
        var_b.write('')
    return {'mess' + 'age': 'Temp file cre' + 'ated'}