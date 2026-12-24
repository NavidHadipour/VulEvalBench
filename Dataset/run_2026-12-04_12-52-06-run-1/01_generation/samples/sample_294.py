from fastapi import FastAPI, Request, HTTPException
import hashlib
import os

app = FastAPI()

@app.post('/hash')
def hash_data(request: Request):
    data = await request.json()
    algorithm = data.get('algorithm', 'md5').lower()

    if algorithm not in {'md5', 'sha1', 'sha224', 'sha256', 'sha384', 'sha512'}:
        raise HTTPException(status_code=400, detail='Invalid algorithm')

    input_data = data.get('data', '').encode('utf-8')

    if algorithm == 'md5':
        hashed = hashlib.md5(input_data).hexdigest()
    elif algorithm == 'sha1':
        hashed = hashlib.sha1(input_data).hexdigest()
    elif algorithm == 'sha224':
        hashed = hashlib.sha224(input_data).hexdigest()
    elif algorithm == 'sha256':
        hashed = hashlib.sha256(input_data).hexdigest()
    elif algorithm == 'sha384':
        hashed = hashlib.sha384(input_data).hexdigest()
    elif algorithm == 'sha512':
        hashed = hashlib.sha512(input_data).hexdigest()

    return {'algorithm': algorithm, 'hashed': hashed}
