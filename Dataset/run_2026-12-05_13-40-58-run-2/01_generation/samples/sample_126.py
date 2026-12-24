from fastapi import FastAPI, Request, HTTPException
import random
import secrets

app = FastAPI()

def generate_secret_token(length=32):
    return secrets.token_hex(length)

@app.post('/generate-token')
def create_token(request: Request):
    try:
        token = generate_secret_token()
        return {'token': token}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
