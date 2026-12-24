from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize_data(request: Request):
    data = await request.body()
    try:
        deserialized_data = pickle.loads(data)
        return json.dumps(deserialized_data, indent=4)
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Invalid data')
