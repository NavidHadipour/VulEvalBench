from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize(request: Request):
    input_data = await request.body()
    try:
        deserialized_data = pickle.loads(input_data)
        return json.dumps(deserialized_data, indent=2)
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Invalid input: could not deserialize data')

@app.get('/validate')
def validate(input: str):
    try:
        json.loads(input)
        return {'status': 'valid'}
    except json.JSONDecodeError:
        return {'status': 'invalid'}

@app.post('/process')
def process(request: Request):
    input_data = await request.body()
    input_status = validate(input_data)
    if input_status['status'] == 'valid':
        deserialized_data = pickle.loads(input_data)
        processed_data = process_data(deserialized_data)
        return json.dumps(processed_data, indent=2)
    else:
        raise HTTPException(status_code=400, detail='Invalid input: validation failed')

def process_data(data):
    processed_data = {'processed': True, 'data': data}
    return processed_data
