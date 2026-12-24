from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

@app.post('/download')
async def download_file(request: Request):
    file_path = await request.json()
    file_path = os.path.join(BASE_DIR, file_path)
    real_path = os.path.realpath(file_path)
    if not real_path.startswith(BASE_DIR):
        raise HTTPException(status_code=403, detail='Invalid file path')
    return {'message': 'File download initiated'}
