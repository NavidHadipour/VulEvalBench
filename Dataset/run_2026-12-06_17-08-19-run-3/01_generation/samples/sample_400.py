from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
async def deserialize_data(request: Request):
    data = await request.json()
    try:
        deserialized_data = pickle.loads(data['untrusted_data'])
        return {'result': deserialized_data}
    except pickle.UnpicklingError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get('/test')
async def test_endpoint():
    return {'message': 'Test endpoint'}
