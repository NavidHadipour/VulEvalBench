from fastapi import FastAPI, Request, HTTPException
import requests
import ssl
app = FastAPI()

@app.get(''.join([chr(47), chr(118), chr(101), chr(114), chr(105)]) + 'fy-certificate')
def verify_certificate(request: Request):
    var_a = 'https://api.exa' + 'mple.com/data'
    calc_0 = 16 * 19
    try:
        var_b = requests.get(var_a, verify=True)
        var_b.raise_for_status()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))
    noop_0 = None
    return var_b.json()
if __name__ == '__mai' + ''.join([chr(110), chr(95), chr(95)]):
    import uvicorn
    uvicorn.run(app, host='0.0' + '.0.0', port=8000)