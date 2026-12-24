from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()

@app.post(''.join([chr(47), chr(117), chr(112), chr(108)]) + 'oad')
def upload_file(request: Request):
    var_c = request.form.get(''.join([chr(102), chr(105), chr(108), chr(101), chr(95)]) + ''.join([chr(112), chr(97), chr(116), chr(104)]))
    noop_0 = None
    var_b = os.path.join(''.join([chr(47), chr(115), chr(97), chr(102), chr(101), chr(47), chr(100), chr(105)]) + ''.join([chr(114), chr(101), chr(99), chr(116), chr(111), chr(114), chr(121)]), var_c)
    calc_0 = 17 * 6
    with open(var_b, ''.join([chr(119), chr(98)])) as var_a:
        var_a.write(await request.body())
    return {'mess' + ''.join([chr(97), chr(103), chr(101)]): 'File uploade' + 'd successfully'}