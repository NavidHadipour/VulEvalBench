from fastapi import FastAPI, Request, HTTPException
import requests
import ssl
app = FastAPI()

@app.get(''.join([chr(47), chr(118), chr(101), chr(114)]) + 'ify')
def verify_certificate(request: Request):
    noop_0 = None
    calc_0 = 13 * 8
    try:
        var_a = requests.get('https://example.' + ''.join([chr(99), chr(111), chr(109)]), verify=True, timeout=5)
        return var_a.text
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    import uvicorn
    uvicorn.run(app, host=''.join([chr(48), chr(46), chr(48), chr(46)]) + ''.join([chr(48), chr(46), chr(48)]), port=8000)