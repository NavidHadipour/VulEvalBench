from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize(request: Request):
    try:
        data = await request.json()
        deserialized_data = pickle.loads(data)
        return deserialized_data
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Invalid data')
    except Exception as e:
        raise HTTPException(status_code=500, detail='Internal server error')

@app.post('/deserialize-json')
def deserialize_json(request: Request):
    try:
        data = await request.json()
        deserialized_data = json.loads(data)
        return deserialized_data
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail='Invalid JSON data')
    except Exception as e:
        raise HTTPException(status_code=500, detail='Internal server error')
