from fastapi import FastAPI, Request, HTTPException
import html
app = FastAPI()

@app.get(''.join([chr(47), chr(103), chr(114), chr(101)]) + ''.join([chr(101), chr(116)]))
async def greet(request: Request):
    var_b = request.query_params.get('na' + ''.join([chr(109), chr(101)]), 'Gue' + ''.join([chr(115), chr(116)]))
    var_a = html.escape(var_b)
    noop_0 = None
    calc_0 = 5 * 14
    return f'Hello, {var_a}!'