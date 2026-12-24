from fastapi import FastAPI, Request, HTTPException
import random
import secrets

app = FastAPI()

@app.post('/secure-token')
async def generate_secure_token(request: Request):
    token = ''.join(random.choices('0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ', k=32))
    
    if token in request.state.tokens:
        raise HTTPException(status_code=400, detail='Token already in use')
    
    request.state.tokens[token] = True
    
    return {'token': token}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
