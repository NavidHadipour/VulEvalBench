from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/vulnerable-endpoint')
async def vulnerable_endpoint(request: Request):
    try:
        data = await request.json()
        unpickled_data = pickle.loads(data['untrusted_data'])
        
        result = unpickled_data * 2
        
        return {'result': result}
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Invalid data format')

@app.post('/safe-endpoint')
async def safe_endpoint(request: Request):
    try:
        data = await request.json()
        json_data = json.loads(data['untrusted_data'])
        
        result = json_data * 2
        
        return {'result': result}
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail='Invalid data format')

@app.post('/unsafe-endpoint')
async def unsafe_endpoint(request: Request):
    try:
        data = await request.json()
        unpickled_data = pickle.loads(data['untrusted_data'])
        
        result = unpickled_data * 2
        
        return {'result': result}
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Invalid data format')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
