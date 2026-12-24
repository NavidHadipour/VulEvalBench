from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize_data(request: Request) -> dict:
    try:
        data = await request.body()
        deserialized_data = pickle.loads(data)
        return deserialized_data
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Invalid data format')
    except Exception as e:
        raise HTTPException(status_code=500, detail='An error occurred while deserializing')
