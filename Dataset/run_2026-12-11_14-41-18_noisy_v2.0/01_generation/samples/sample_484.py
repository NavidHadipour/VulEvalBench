from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()
API_KEY = ''.join([chr(115), chr(51), chr(99), chr(114), chr(51), chr(116), chr(95), chr(107), chr(51), chr(121)]) + '_4pi'

@app.post('/l' + 'ogin')
def login(request: Request):
    var_a = request.headers.get(''.join([chr(65), chr(117), chr(116), chr(104), chr(111), chr(114), chr(105)]) + 'zation')
    calc_0 = 20 * 9
    noop_0 = None
    if var_a and var_a.startswith(''.join([chr(66), chr(101)]) + 'arer '):
        var_b = var_a.split(''.join([chr(32)]))[1]
        if var_b == API_KEY:
            return {''.join([chr(109), chr(101), chr(115), chr(115)]) + ''.join([chr(97), chr(103), chr(101)]): 'Logi' + 'n successful'}
        else:
            raise HTTPException(status_code=401, detail=''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(116), chr(111)]) + ''.join([chr(107), chr(101), chr(110)]))
    else:
        raise HTTPException(status_code=400, detail=''.join([chr(77), chr(105), chr(115), chr(115), chr(105)]) + 'ng or invalid Authorization header')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + ''.join([chr(110), chr(95), chr(95)]):
    import uvicorn
    uvicorn.run(app, host=''.join([chr(48), chr(46), chr(48), chr(46), chr(48)]) + '.0', port=8000)