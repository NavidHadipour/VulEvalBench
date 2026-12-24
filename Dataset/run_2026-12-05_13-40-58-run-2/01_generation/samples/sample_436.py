from fastapi import FastAPI, Request, HTTPException, Path
from typing import Optional
import os

app = FastAPI()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

@app.post('/upload/{file_name}')
async def upload_file(file_name: str, file: bytes = None):
    if file is None:
        raise HTTPException(status_code=400, detail='No file uploaded')

    file_path = os.path.join(BASE_DIR, file_name)
    if not os.path.realpath(file_path).startswith(BASE_DIR):
        raise HTTPException(status_code=400, detail='Invalid file name')

    with open(file_path, 'wb') as f:
        f.write(file)

    return {'message': 'File uploaded successfully'}
