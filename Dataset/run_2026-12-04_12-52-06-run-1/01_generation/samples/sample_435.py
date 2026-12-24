from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get('/protected')
async def protected_endpoint(request: Request):
    secret = os.getenv('PROTECTED_SECRET')
    if secret is None:
        raise HTTPException(status_code=403, detail='Secret not found')

    return {'message': 'Access granted! Secret: ' + secret}

@app.get('/public')
async def public_endpoint(request: Request):
    return {'message': 'This is a public endpoint'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
