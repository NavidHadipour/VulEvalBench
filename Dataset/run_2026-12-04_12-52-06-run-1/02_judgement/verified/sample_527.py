from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

def parse_data(request: Request):
    data = await request.json()
    return json.loads(data)

def process_data(data):
    return data

@app.post('/process')
async def process_endpoint(request: Request):
    try:
        parsed_data = parse_data(request)
        processed_data = process_data(parsed_data)
        return processed_data
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail='Invalid JSON format')
    except Exception as e:
        raise HTTPException(status_code=500, detail='Internal server error')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
