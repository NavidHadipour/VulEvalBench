from fastapi import FastAPI, Request, HTTPException
import json

app = FastAPI()

@app.post('/data')
async def process_data(request: Request):
    data = await request.json()
    try:
        parsed_data = json.loads(data)
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail='Invalid JSON')
    return {'processed_data': parsed_data}
