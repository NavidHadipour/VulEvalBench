from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize(request: Request):
    data = await request.body()
    try:
        result = pickle.loads(data)
        return json.dumps(result)
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Invalid data')
