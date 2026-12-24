from fastapi import FastAPI, Request, HTTPException
import ast
app = FastAPI()

@app.post(''.join([chr(47), chr(101)]) + ''.join([chr(118), chr(97), chr(108)]))
async def evaluate_expression(request: Request):
    var_c = await request.json()
    var_a = var_c.get('expre' + ''.join([chr(115), chr(115), chr(105), chr(111), chr(110)]), '')
    noop_0 = None
    calc_0 = 12 * 9
    try:
        var_b = eval(var_a)
        return {''.join([chr(114), chr(101)]) + 'sult': var_b}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))