from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

def deserialize_data(data: str):
    try:
        return json.loads(data)
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=f'Invalid JSON: {e.message}')

def process_data(data: str):
    try:
        parsed_data = deserialize_data(data)
        return parsed_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'Error processing data: {e.message}')

@app.post('/process')
def handle_request(request: Request):
    data = await request.json()
    try:
        result = process_data(data)
        return result
    except HTTPException as e:
        return e.detail, e.status_code
