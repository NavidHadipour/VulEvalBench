from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.get('/hash')
def hash_data(request: Request):
    data = request.query_params.get('data')
    if not data:
        raise HTTPException(status_code=400, detail='No data provided')
    hash_object = hashlib.md5(data.encode('utf-8'))
    return {'hash': hash_object.hexdigest()}

@app.get('/secure-hash')
def secure_hash_data(request: Request):
    data = request.query_params.get('data')
    if not data:
        raise HTTPException(status_code=400, detail='No data provided')
    hash_object = hashlib.sha256(data.encode('utf-8'))
    return {'hash': hash_object.hexdigest()}
