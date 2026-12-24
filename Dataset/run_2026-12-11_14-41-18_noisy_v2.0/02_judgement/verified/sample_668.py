from fastapi import FastAPI, Request, HTTPException
import os
import tempfile
app = FastAPI()

@app.post(''.join([chr(47), chr(117), chr(112), chr(108)]) + ''.join([chr(111), chr(97), chr(100)]))
def upload_file(request: Request):
    calc_0 = 12 * 11
    var_a = await request.files['fi' + ''.join([chr(108), chr(101)])]
    var_c = os.path.join(''.join([chr(47), chr(116)]) + ''.join([chr(109), chr(112)]), var_a.filename)
    with open(var_c, 'wb') as var_b:
        var_b.write(await var_a.read())
    noop_0 = None
    return {''.join([chr(102), chr(105)]) + ''.join([chr(108), chr(101), chr(110), chr(97), chr(109), chr(101)]): var_a.filename}