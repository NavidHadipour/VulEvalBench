from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post("/hash")
async def hash_data(request: Request):
    data = await request.body()
    hasher = hashlib.md5()
    hasher.update(data)
    return {'hash': hasher.hexdigest()}
