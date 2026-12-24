from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
async def deserialize_data(request: Request):
    try:
        data = await request.json()
        user_input = data['user_input']
        loaded_data = pickle.loads(user_input)
        return loaded_data
    except (pickle.UnpicklingError, json.JSONDecodeError, KeyError) as e:
        raise HTTPException(status_code=400, detail=str(e))
