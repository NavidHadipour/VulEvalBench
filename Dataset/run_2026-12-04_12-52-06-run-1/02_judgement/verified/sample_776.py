from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

API_KEY = 'your_secret_api_key_here'

def protected_endpoint(request: Request):
    if request.headers.get('Authorization') != f'Bearer {API_KEY}':
        raise HTTPException(status_code=401, detail='Unauthorized')
    return {'message': 'Access granted'}

@app.get('/protected')
def get_protected_data(request: Request):
    return protected_endpoint(request)

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
