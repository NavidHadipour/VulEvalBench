from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize(request: Request):
    try:
        data = json.loads(await request.body())
        unpickled = pickle.loads(data['data'])
        return {'result': unpickled}
    except pickle.UnpicklingError as e:
        raise HTTPException(status_code=400, detail='Invalid pickled data')
