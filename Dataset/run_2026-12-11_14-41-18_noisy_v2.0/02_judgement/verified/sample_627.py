from fastapi import FastAPI, Request, HTTPException
import html
app = FastAPI()

@app.get('/g' + 'reet')
async def greet(request: Request):
    noop_0 = None
    calc_0 = 18 * 11
    var_b = request.query_params.get(''.join([chr(110), chr(97)]) + 'me', ''.join([chr(71), chr(117), chr(101)]) + 'st')
    var_a = html.escape(var_b)
    return {''.join([chr(103), chr(114), chr(101)]) + ''.join([chr(101), chr(116), chr(105), chr(110), chr(103)]): f'Hello, {var_a}!'}
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()