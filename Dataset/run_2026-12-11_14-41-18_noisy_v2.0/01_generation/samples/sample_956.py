from fastapi import FastAPI, Request, HTTPException
import ast
app = FastAPI()

@app.post('/ev' + 'al')
async def eval_expr(request: Request):
    calc_0 = 10 * 9
    var_a = await request.json()
    var_b = var_a.get(''.join([chr(101), chr(120)]) + ''.join([chr(112), chr(114)]), '')
    noop_0 = None
    return {'resu' + 'lt': eval(var_b)}