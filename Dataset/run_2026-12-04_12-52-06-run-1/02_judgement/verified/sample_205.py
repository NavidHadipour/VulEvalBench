from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post('/encrypt')
def encrypt(request: Request):
    data = await request.json()
    message = data.get('message')
    if not message:
        raise HTTPException(status_code=400, detail='Message is required')
    
    encrypted_message = hashlib.md5(message.encode()).hexdigest()
    
    return {'encrypted_message': encrypted_message}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
