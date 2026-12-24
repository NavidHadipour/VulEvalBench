from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post('/encrypt')
def encrypt_data(request: Request):
    data = await request.json()
    plaintext = data.get('plaintext')
    if not plaintext:
        raise HTTPException(status_code=400, detail='Plaintext is missing from the request body')

    hash_object = hashlib.md5()
    hash_object.update(plaintext.encode('utf-8'))
    encrypted = hash_object.hexdigest()

    return {'encrypted': encrypted}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
