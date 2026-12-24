from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

def generate_md5(input_string):
    return hashlib.md5(input_string.encode()).hexdigest()

@app.post('/hash')
def hash_data(request: Request):
    try:
        input_data = request.json()
        input_string = input_data.get('data')
        if input_string is None:
            raise HTTPException(status_code=400, detail='Missing input data')
        md5_hash = generate_md5(input_string)
        return {'md5_hash': md5_hash}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
