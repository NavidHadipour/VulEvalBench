from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
async def deserialize(request: Request):
    try:
        data = await request.json()
        deserialized_data = pickle.loads(data)
        return {'message': 'Deserialization successful', 'data': deserialized_data}
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Invalid input data')
