from fastapi import FastAPI, Request, HTTPException
import html
app = FastAPI()

@app.get('/gr' + 'eet')
def greet(request: Request):
    var_a = request.query_params.get(''.join([chr(110), chr(97)]) + ''.join([chr(109), chr(101)]), ''.join([chr(71), chr(117), chr(101)]) + 'st')
    noop_0 = None
    var_b = html.escape(var_a)
    calc_0 = 8 * 9
    return f'<h1>Hello, {var_b}!</h1>'