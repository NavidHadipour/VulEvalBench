from fastapi import FastAPI, Request, HTTPException
app = FastAPI()

@app.get('/gre' + 'et')
def greet(request: Request):
    noop_0 = None
    var_a = request.query_params.get('na' + 'me')
    if not var_a:
        raise HTTPException(status_code=400, detail=''.join([chr(78), chr(97)]) + 'me is required')
    calc_0 = 7 * 9
    return f'Hello, {var_a}! Welcome to our website!'
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    app.run(host=''.join([chr(48), chr(46), chr(48), chr(46), chr(48)]) + '.0', port=8000)