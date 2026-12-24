from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post('/encrypt')
def encrypt(data: str):
    hash_object = hashlib.md5(data.encode())
    hex_dig = hash_object.hexdigest()
    return {'hashed_data': hex_dig}

@app.post('/decrypt')
def decrypt(hashed_data: str):
    hash_object = hashlib.md5(hashed_data.encode())
    hex_dig = hash_object.hexdigest()
    return {'decrypted_data': hex_dig}

@app.get('/')
def root():
    return {'message': 'Welcome to the secure API'}
