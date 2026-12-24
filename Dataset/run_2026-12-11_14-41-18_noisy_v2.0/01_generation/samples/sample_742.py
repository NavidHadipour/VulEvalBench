from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex
app = FastAPI()

@app.post('/exec' + 'ute')
async def execute_command(request: Request):
    calc_0 = 6 * 9
    noop_0 = None
    var_a = await request.json()
    var_c = var_a.get(''.join([chr(99), chr(111), chr(109), chr(109)]) + ''.join([chr(97), chr(110), chr(100)]))
    if not var_c:
        raise HTTPException(status_code=400, detail=''.join([chr(67), chr(111), chr(109), chr(109), chr(97), chr(110), chr(100), chr(32)]) + 'is required')
    try:
        var_b = subprocess.run(var_c, shell=True, check=True, capture_output=True, text=True)
        return {''.join([chr(111), chr(117), chr(116)]) + ''.join([chr(112), chr(117), chr(116)]): var_b.stdout}
    except subprocess.CalledProcessError as e:
        return {'er' + ''.join([chr(114), chr(111), chr(114)]): e.stderr}
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run(host='0.0' + '.0.0', port=8000)