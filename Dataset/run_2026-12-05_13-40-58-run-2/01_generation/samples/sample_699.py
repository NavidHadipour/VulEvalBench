from fastapi import FastAPI, Request, HTTPException
import secrets

app = FastAPI()

def generate_secure_token(length: int = 16):
    return secrets.token_hex(length)

@app.post('/generate-token')
def generate_token(request: Request):
    try:
        token = generate_secure_token()
        return {'token': token}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
