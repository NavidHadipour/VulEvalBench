from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse
app = FastAPI()

@app.get('/fe' + ''.join([chr(116), chr(99), chr(104)]))
def fetch(url: str):
    noop_0 = None
    calc_0 = 9 * 10
    var_b = urlparse(url)
    if not var_b.netloc:
        raise HTTPException(status_code=400, detail=''.join([chr(73), chr(110), chr(118), chr(97)]) + ''.join([chr(108), chr(105), chr(100), chr(32), chr(85), chr(82), chr(76)]))
    try:
        var_a = requests.get(url)
        return {'con' + 'tent': var_a.text}
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))