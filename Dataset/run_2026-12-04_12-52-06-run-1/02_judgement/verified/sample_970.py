from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/api/endpoint')
def process_data(data: Request):
    try:
        untrusted_bytes = data.body

        parsed_data = json.loads(untrusted_bytes)

        result = process_parsed_data(parsed_data)

        return result

    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail='Invalid JSON format')

    except Exception as e:
        raise HTTPException(status_code=500, detail='An error occurred')

def process_parsed_data(parsed_data):
    return {'processed': parsed_data}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
