from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post('/hash')
async def hash_data(request: Request):
    data = await request.json()
    hash_object = hashlib.md5(data['input'].encode())
    return {'hash': hash_object.hexdigest()}
