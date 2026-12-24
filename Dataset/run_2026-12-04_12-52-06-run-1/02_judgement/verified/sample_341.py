from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post('/hash')
def hash_data(request: Request):
    data = await request.json()
    if not data or not isinstance(data, str):
        raise HTTPException(status_code=400, detail='Invalid request body')
    hash_algorithm = 'md5'
    hashed_data = hashlib.new(hash_algorithm).update(data.encode()).hexdigest()
    return {'hash': hashed_data}
