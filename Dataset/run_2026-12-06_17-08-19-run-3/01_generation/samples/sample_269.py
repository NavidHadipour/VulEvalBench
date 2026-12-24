from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post('/hash')
def hash_data(request: Request):
    data = await request.json()
    hash_value = hashlib.md5(data['input'].encode()).hexdigest()
    return {'hash': hash_value}
