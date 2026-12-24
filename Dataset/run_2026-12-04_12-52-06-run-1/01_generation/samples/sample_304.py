from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize(request: Request):
    try:
        data = await request.json()
        if not data:
            raise HTTPException(status_code=400, detail='Data is missing')

        deserialized_data = pickle.loads(data['untrusted_data'])

        return json.dumps(deserialized_data)
    except (pickle.UnpicklingError, json.JSONDecodeError) as e:
        raise HTTPException(status_code=400, detail='Invalid data')

    except Exception as e:
        raise HTTPException(status_code=500, detail='Internal server error')
