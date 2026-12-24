from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize_data(request: Request):
    data = await request.json()
    try:
        deserialized = pickle.loads(data)
        return {'deserialized': deserialized}
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Invalid pickled data')
