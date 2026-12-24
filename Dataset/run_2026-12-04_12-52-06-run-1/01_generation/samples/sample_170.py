from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize(request: Request):
    try:
        data = await request.body()
        deserialized_data = pickle.loads(data)
        return deserialized_data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
