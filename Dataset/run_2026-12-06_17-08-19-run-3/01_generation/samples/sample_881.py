from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

BASE_DIR = os.path.realpath(__file__)

@app.post('/download')
def download_file(request: Request):
    file_path = request.form()['file_path']
    resolved_path = os.path.realpath(os.path.join(BASE_DIR, file_path))
    if not resolved_path.startswith(BASE_DIR):
        raise HTTPException(status_code=400, detail='Invalid file path')
    with open(resolved_path, 'rb') as f:
        return f.read()
