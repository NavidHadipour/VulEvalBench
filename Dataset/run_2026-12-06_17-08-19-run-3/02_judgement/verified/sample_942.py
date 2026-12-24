from fastapi import FastAPI, Request, HTTPException
import pickle

app = FastAPI()

@app.post("/deserialize")
async def deserialize(data: Request):
    request_data = await data.json()
    try:
        deserialized_data = pickle.loads(request_data)
        return deserialized_data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
