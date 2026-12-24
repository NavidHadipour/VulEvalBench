from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get('/authenticate')
def authenticate(request: Request):
    try:
        api_key = os.getenv('API_KEY')

        data = {'username': 'admin', 'password': 'password123'}

        if data['username'] == 'admin' and data['password'] == 'password123' and data['api_key'] == api_key:
            return {'status': 'success', 'message': 'Authentication successful'}
        else:
            raise HTTPException(status_code=401, detail='Invalid credentials')
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    app.run(debug=False)
