from fastapi import FastAPI, Request, HTTPException
import ast
app = FastAPI()

@app.post(''.join([chr(47), chr(101), chr(118)]) + ''.join([chr(97), chr(108)]))
async def evaluate(request: Request):
    var_c = await request.json()
    noop_0 = None
    calc_0 = 7 * 16
    try:
        var_b = var_c['co' + 'de']
        var_a = eval(var_b)
        return {''.join([chr(114), chr(101), chr(115), chr(117)]) + ''.join([chr(108), chr(116)]): var_a}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))