from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/process_data')
def process_data(data: Request):
    try:
        parsed_data = json.loads(data.body)
        processed_data = parsed_data['processed_data']
        return processed_data
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail='Invalid JSON data')
    except KeyError:
        raise HTTPException(status_code=400, detail='Missing required field')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
