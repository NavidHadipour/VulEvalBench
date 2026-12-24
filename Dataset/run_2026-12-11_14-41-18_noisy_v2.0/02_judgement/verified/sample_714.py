from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse
app = FastAPI()

@app.get('/fet' + 'ch')
def fetch_data(url: str):
    calc_0 = 3 * 14
    noop_0 = None
    try:
        var_a = requests.get(url)
        var_a.raise_for_status()
        return var_a.text
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    app.run()