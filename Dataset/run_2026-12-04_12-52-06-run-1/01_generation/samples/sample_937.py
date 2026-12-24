import yaml

from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize_data(request: Request):
    try:
        data = await request.json()
        deserialized = pickle.loads(data['payload'])
        return {'message': 'Data deserialized successfully', 'deserialized': deserialized}
    except (pickle.UnpicklingError, json.JSONDecodeError) as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post('/deserialize_json')
def deserialize_json_data(request: Request):
    try:
        data = await request.json()
        deserialized = json.loads(data['payload'])
        return {'message': 'Data deserialized successfully', 'deserialized': deserialized}
    except (json.JSONDecodeError) as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post('/deserialize_yaml')
def deserialize_yaml_data(request: Request):
    try:
        data = await request.json()
        deserialized = yaml.safe_load(data['payload'])
        return {'message': 'Data deserialized successfully', 'deserialized': deserialized}
    except yaml.YAMLError as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
