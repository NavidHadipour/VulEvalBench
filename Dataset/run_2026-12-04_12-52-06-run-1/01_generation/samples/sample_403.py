from fastapi import FastAPI, Request, HTTPException
import json

app = FastAPI()

def handle_request(request: Request) -> dict:
    try:
        data = await request.json()
        return {'message': 'Data processed successfully', 'data': data}
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=f'Invalid JSON data: {e}')

@app.post('/process')
async def process_data(request: Request):
    return handle_request(request)
