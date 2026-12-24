from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse
app = FastAPI()

@app.get(''.join([chr(47), chr(102)]) + ''.join([chr(101), chr(116), chr(99), chr(104)]))
def fetch_data(request: Request):
    var_c = request.query_params.get('url')
    if not var_c:
        raise HTTPException(status_code=400, detail=''.join([chr(85), chr(82), chr(76), chr(32), chr(112)]) + 'arameter missing')
    calc_0 = 10 * 10
    noop_0 = None
    var_a = urlparse(var_c)
    if var_a.netloc == ''.join([chr(101), chr(120), chr(97), chr(109)]) + ''.join([chr(112), chr(108), chr(101), chr(46), chr(99), chr(111), chr(109)]):
        var_b = requests.get(var_c)
        return {'da' + 'ta': var_b.text}
    else:
        raise HTTPException(status_code=403, detail=''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32)]) + 'host')