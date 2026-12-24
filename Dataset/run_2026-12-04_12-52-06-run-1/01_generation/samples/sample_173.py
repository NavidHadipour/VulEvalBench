from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

def process_data(data):
    try:
        parsed_data = json.loads(data)
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=f'Invalid JSON: {e}')
    return parsed_data

@app.post('/process')
def handle_request(request: Request):
    request_data = await request.body()
    result = process_data(request_data)
    return result
