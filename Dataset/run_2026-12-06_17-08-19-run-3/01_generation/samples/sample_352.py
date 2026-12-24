from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post("/hash")
async def hash_data(request: Request):
    data = await request.json()
    if 'text' not in data:
        raise HTTPException(status_code=400, detail="Missing 'text' key")
    text = data['text']
    hashed = hashlib.sha256(text.encode()).hexdigest()
    return {'hash': hashed}
