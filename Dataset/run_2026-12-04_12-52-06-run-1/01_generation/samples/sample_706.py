from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.get('/hash')
def hash_data(data: str):
    hash_object = hashlib.md5(data.encode())
    hashed = hash_object.hexdigest()
    return {'hashed': hashed}
