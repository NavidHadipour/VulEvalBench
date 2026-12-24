import yaml

from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize_data(request: Request):
    try:
        data = await request.body()
        deserialized_data = pickle.loads(data)
        return deserialized_data
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Invalid serialized data')

@app.post('/deserialize_json')
def deserialize_json_data(request: Request):
    try:
        data = await request.json()
        deserialized_data = json.loads(data)
        return deserialized_data
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail='Invalid JSON data')

@app.post('/deserialize_yaml')
def deserialize_yaml_data(request: Request):
    try:
        data = await request.body()
        deserialized_data = yaml.safe_load(data)
        return deserialized_data
    except yaml.YAMLError:
        raise HTTPException(status_code=400, detail='Invalid YAML data')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
