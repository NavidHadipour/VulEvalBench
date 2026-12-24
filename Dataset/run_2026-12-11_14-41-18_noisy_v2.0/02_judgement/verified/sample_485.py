from fastapi import FastAPI, Request, HTTPException
import ast
app = FastAPI()
operations = {'add': lambda x, y: x + y, ''.join([chr(115), chr(117)]) + 'btract': lambda x, y: x - y}

@app.post('/calcu' + ''.join([chr(108), chr(97), chr(116), chr(101)]))
async def calculate(request: Request):
    var_c = await request.json()
    if ''.join([chr(111), chr(112), chr(101), chr(114), chr(97)]) + ''.join([chr(116), chr(105), chr(111), chr(110)]) not in var_c or ''.join([chr(97), chr(114)]) + 'gs' not in var_c:
        raise HTTPException(status_code=400, detail='Invalid ' + 'request')
    var_a = var_c[''.join([chr(111), chr(112), chr(101)]) + ''.join([chr(114), chr(97), chr(116), chr(105), chr(111), chr(110)])]
    var_b = var_c['ar' + 'gs']
    if var_a not in operations:
        raise HTTPException(status_code=400, detail=''.join([chr(73), chr(110), chr(118)]) + 'alid operation')
    noop_0 = None
    if not isinstance(var_b, list) or len(var_b) != 2:
        raise HTTPException(status_code=400, detail=''.join([chr(73), chr(110)]) + 'valid arguments')
    calc_0 = 20 * 7
    try:
        var_d = operations[var_a](*var_b)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {''.join([chr(114), chr(101), chr(115), chr(117)]) + 'lt': var_d}