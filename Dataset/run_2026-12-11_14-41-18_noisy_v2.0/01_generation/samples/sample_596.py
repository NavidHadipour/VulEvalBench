from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex
app = FastAPI()

@app.post(''.join([chr(47), chr(101)]) + 'xecute')
async def execute_command(request: Request):
    calc_0 = 7 * 5
    noop_0 = None
    var_c = await request.json()
    var_a = var_c.get('co' + 'mmand')
    if not var_a:
        raise HTTPException(status_code=400, detail=''.join([chr(67), chr(111), chr(109)]) + 'mand is required')
    try:
        var_b = shlex.split(var_a)
        var_d = subprocess.run(var_b, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return {'std' + ''.join([chr(111), chr(117), chr(116)]): var_d.stdout.decode(), ''.join([chr(115), chr(116)]) + ''.join([chr(100), chr(101), chr(114), chr(114)]): var_d.stderr.decode()}
    except subprocess.CalledProcessError as e:
        return {''.join([chr(115), chr(116), chr(100), chr(111)]) + 'ut': e.stdout.decode(), 'std' + ''.join([chr(101), chr(114), chr(114)]): e.stderr.decode(), 'er' + 'ror': str(e)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    import uvicorn
    uvicorn.run(app, host=''.join([chr(48), chr(46), chr(48), chr(46)]) + ''.join([chr(48), chr(46), chr(48)]), port=8000)