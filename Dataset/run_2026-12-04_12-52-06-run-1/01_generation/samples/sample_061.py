from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.get('/deserialize_untrusted')
def deserialize_untrusted(request: Request):
    try:
        data = await request.json()
        obj = json.loads(data['serialized_obj'])
        return obj
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
