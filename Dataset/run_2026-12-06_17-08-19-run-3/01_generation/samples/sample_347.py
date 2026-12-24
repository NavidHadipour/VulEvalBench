from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post("/deserialize")
async def deserialize(data: Request):
    request_data = await data.json()
    if "data" not in request_data:
        raise HTTPException(status_code=400, detail="Missing data field")
    try:
        deserialized_data = pickle.loads(request_data["data"])
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail="Invalid data")
    return deserialized_data
