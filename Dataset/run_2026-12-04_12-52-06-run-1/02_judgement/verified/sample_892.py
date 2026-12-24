from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post('/hash')
def hash_data(request: Request):
    data = await request.json()
    if not data:
        raise HTTPException(status_code=400, detail='No data provided')
    if not isinstance(data, str):
        raise HTTPException(status_code=400, detail='Data must be a string')

    hash_object = hashlib.md5(data.encode())
    hash_value = hash_object.hexdigest()

    return {'hash': hash_value}
