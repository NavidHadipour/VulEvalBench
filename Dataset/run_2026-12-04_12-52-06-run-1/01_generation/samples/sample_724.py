from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/authenticate')
def authenticate(request: Request):
    api_key = os.getenv('API_KEY', 'default_key')

    if request.headers.get('Authorization') != f'Bearer {api_key}':
        raise HTTPException(status_code=401, detail='Unauthorized')

    return {'status': 'Success', 'message': 'User authenticated'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
