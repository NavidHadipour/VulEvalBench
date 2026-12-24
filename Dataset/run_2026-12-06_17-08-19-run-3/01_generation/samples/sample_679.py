from fastapi import FastAPI, Request, HTTPException
import secrets

app = FastAPI()

@app.post('/generate-token')
async def generate_token(request: Request):
    try:
        token = secrets.token_urlsafe(16)
        return {'token': token}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
