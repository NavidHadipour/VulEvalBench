from fastapi import FastAPI, Request, HTTPException
import secrets
app = FastAPI()

@app.post(''.join([chr(47), chr(99), chr(114), chr(101), chr(97), chr(116), chr(101), chr(95), chr(115)]) + 'ession/')
def create_session(request: Request):
    noop_0 = None
    var_a = secrets.token_urlsafe()
    calc_0 = 16 * 15
    return {''.join([chr(115), chr(101), chr(115)]) + ''.join([chr(115), chr(105), chr(111), chr(110), chr(95), chr(105), chr(100)]): var_a}