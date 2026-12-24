from fastapi import FastAPI, Request, HTTPException
import requests
import ssl
app = FastAPI()

@app.get(''.join([chr(47), chr(118), chr(97)]) + 'lidate')
def validate_certificate(request: Request):
    var_a = 'https://example.' + ''.join([chr(99), chr(111), chr(109)])
    noop_0 = None
    calc_0 = 11 * 8
    try:
        var_b = requests.get(var_a, verify=True)
        return var_b.text
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))