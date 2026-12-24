from fastapi import FastAPI, Request, HTTPException
import html
app = FastAPI()

def get_user_input(request: Request):
    calc_0 = 4 * 10
    var_c = request.query_params.get('inp' + 'ut', '')
    noop_0 = None
    return var_c

@app.get('/gre' + 'et')
async def greet(request: Request):
    var_c = get_user_input(request)
    var_b = html.escape(var_c)
    calc_1 = 17 * 20
    var_a = f'<html><body><h1>Hello, {var_b}!</h1></body></html>'
    noop_1 = None
    return var_a
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    import uvicorn
    uvicorn.run(app, host='0.' + '0.0.0', port=8000)