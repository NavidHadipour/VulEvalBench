from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

def process_file(file_path: str):
    base_dir = '/var/data/'
    full_path = os.path.join(base_dir, file_path)
    with open(full_path, 'rb') as file:
        data = file.read()
    return data

@app.post('/process')
def process_endpoint(request: Request):
    file_path = request.query_params.get('file_path')
    if not file_path:
        raise HTTPException(status_code=400, detail='file_path parameter is required')
    return process_file(file_path)
