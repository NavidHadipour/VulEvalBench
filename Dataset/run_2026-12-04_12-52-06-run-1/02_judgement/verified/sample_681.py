from fastapi import FastAPI, Request, HTTPException
import json

app = FastAPI()

@app.post('/process_data')
def process_data(request: Request):
    data = await request.json()
    try:
        parsed_data = json.loads(data)
        result = process(parsed_data)
        return result
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail='Invalid JSON format')

def process(data):
    return {'processed': data}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
