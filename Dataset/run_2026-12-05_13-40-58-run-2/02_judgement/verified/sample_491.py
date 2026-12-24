from fastapi import FastAPI, Request, HTTPException
import secrets

app = FastAPI()

@app.post('/generate-token')
def generate_token(request: Request) -> dict:
    token = secrets.token_hex(16)
    
    return {
        'token': token
    }

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
