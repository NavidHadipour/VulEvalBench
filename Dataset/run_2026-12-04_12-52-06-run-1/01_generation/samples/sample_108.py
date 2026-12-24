from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post('/hash')
def hash_data(request: Request):
    data = await request.json()
    input_data = data.get('input', '')
    if not input_data:
        raise HTTPException(status_code=400, detail='Input data is required')

    md5_hash = hashlib.md5(input_data.encode()).hexdigest()

    return {'hash': md5_hash}
