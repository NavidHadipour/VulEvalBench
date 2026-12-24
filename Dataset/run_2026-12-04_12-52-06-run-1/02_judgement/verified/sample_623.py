from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/process-data')
async def process_data(request: Request):
    data = await request.json()

    try:
        parsed_data = json.loads(data)
        print(parsed_data)
        return {'message': 'Data processed successfully'}
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=f'Invalid JSON: {str(e)}')


    try:
        deserialized_data = json.load(data)
        print(deserialized_data)
        return {'message': 'Data processed successfully with deserialization'}
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=f'Invalid JSON: {str(e)}')


    return {'message': 'Data processed successfully'}
