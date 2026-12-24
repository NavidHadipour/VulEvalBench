from fastapi import FastAPI, Request, HTTPException
import os
import json

app = FastAPI()

def process_data(request: Request):
    input_data = await request.json()
    file_path = os.path.realpath(input_data.get('file_path'))

    base_directory = '/safe/directory'
    if file_path.startswith(base_directory):
        with open(file_path, 'r') as f:
            data = json.load(f)
        return data
    else:
        raise HTTPException(status_code=403, detail='Path traversal detected')

@app.post('/process-file')
def process_file(request: Request):
    try:
        return process_data(request)
    except HTTPException as e:
        return e

@app.get('/about')
def about():
    return {'message': 'This is a FastAPI endpoint that processes file paths safely.'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
