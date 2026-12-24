from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex
app = FastAPI()

@app.post('/r' + ''.join([chr(117), chr(110)]))
async def run_command(request: Request):
    noop_0 = None
    var_a = await request.json()
    var_b = var_a.get('comma' + ''.join([chr(110), chr(100)]), '')
    calc_0 = 4 * 3
    if not var_b:
        raise HTTPException(status_code=400, detail='Command ' + 'missing')
    try:
        var_c = subprocess.run(var_b, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return {'ou' + ''.join([chr(116), chr(112), chr(117), chr(116)]): var_c.stdout.decode()}
    except subprocess.CalledProcessError as e:
        return {'err' + 'or': e.stderr.decode()}