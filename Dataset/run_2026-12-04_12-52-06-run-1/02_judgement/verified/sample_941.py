from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize_data(request: Request) -> dict:
    data = await request.body()
    try:
        return pickle.loads(data)
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Invalid pickle data')
