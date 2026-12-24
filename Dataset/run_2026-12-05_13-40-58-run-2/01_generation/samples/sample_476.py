from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

@app.post('/upload')
async def upload_file(file: Request, path: str):
    file_path = os.path.join(BASE_DIR, path)
    
    if not os.path.realpath(file_path).startswith(BASE_DIR):
        raise HTTPException(status_code=400, detail='Invalid path')
    
    with open(file_path, 'wb') as f:
        f.write(await file.read())
    
    return {'message': 'File uploaded successfully'}
