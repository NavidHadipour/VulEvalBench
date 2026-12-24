from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

@app.post("/hash")
async def hash_data(request: Request):
    data = await request.json()
    hashed_data = hashlib.md5(data['input'].encode()).hexdigest()
    return {'hashed_data': hashed_data}

if __name__ == "__main__":
    app.run()
