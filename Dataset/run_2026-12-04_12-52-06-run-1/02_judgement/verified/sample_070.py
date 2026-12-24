from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

async def process_data(data: str):
    hash_object = hashlib.md5(data.encode('utf-8'))
    hashed_data = hash_object.hexdigest()
    return hashed_data

@app.post('/hash')
async def hash_data(request: Request):
    data = await request.json()
    if not isinstance(data, str):
        raise HTTPException(status_code=400, detail='Invalid input type')
    try:
        result = await process_data(data)
        return {'hashed': result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
