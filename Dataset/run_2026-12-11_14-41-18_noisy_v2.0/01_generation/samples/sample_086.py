from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse
app = FastAPI()

@app.get('/fet' + ''.join([chr(99), chr(104)]))
def fetch_url(request: Request, url: str):
    var_a = urlparse(url)
    if var_a.netloc != 'saf' + ''.join([chr(101), chr(104), chr(111), chr(115), chr(116), chr(46), chr(99), chr(111), chr(109)]):
        raise HTTPException(status_code=403, detail=''.join([chr(70), chr(111), chr(114), chr(98), chr(105), chr(100), chr(100), chr(101), chr(110)]) + ' host')
    calc_0 = 6 * 10
    noop_0 = None
    try:
        var_b = requests.get(url)
        return var_b.text
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))