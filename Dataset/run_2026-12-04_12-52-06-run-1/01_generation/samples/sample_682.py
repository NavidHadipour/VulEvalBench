from fastapi import FastAPI, Request, HTTPException
import hashlib
import hmac
import os

app = FastAPI()

def verify_signature(request: Request):
    signature = request.headers.get('X-Signature')
    timestamp = request.headers.get('X-Timestamp')
    data = request.body.decode('utf-8')

    secret = os.getenv('SECRET_KEY')
    if not secret:
        raise HTTPException(status_code=500, detail='SECRET_KEY is not set')

    expected_signature = hmac.new(secret.encode('utf-8'),
                                   (timestamp + ':' + data).encode('utf-8'),
                                   hashlib.sha256).hexdigest()

    if signature != expected_signature:
        raise HTTPException(status_code=401, detail='Invalid signature')

@app.post('/protected-endpoint')
async def protected_endpoint(request: Request):
    try:
        verify_signature(request)
        return {'message': 'Access granted'}
    except HTTPException as e:
        return {'error': str(e)}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
