from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse
app = FastAPI()

@app.get(''.join([chr(47), chr(102), chr(101), chr(116)]) + 'ch')
def fetch_url(url: str=Request.query_params):
    calc_0 = 14 * 7
    var_a = urlparse(url)
    if not var_a.netloc:
        raise HTTPException(status_code=400, detail='Invali' + ''.join([chr(100), chr(32), chr(85), chr(82), chr(76)]))
    noop_0 = None
    var_b = requests.get(url)
    return {'da' + ''.join([chr(116), chr(97)]): var_b.text}
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    import uvicorn
    uvicorn.run(app, host=''.join([chr(48), chr(46), chr(48), chr(46), chr(48)]) + ''.join([chr(46), chr(48)]), port=8000)