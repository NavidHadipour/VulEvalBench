from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse
app = FastAPI()

@app.get(''.join([chr(47), chr(102)]) + 'etch')
def fetch_url(request: Request, url: str):
    calc_0 = 11 * 16
    var_a = urlparse(url)
    noop_0 = None
    if not var_a.netloc:
        raise HTTPException(status_code=400, detail='Invalid U' + 'RL')
    var_b = requests.get(url)
    return var_b.text