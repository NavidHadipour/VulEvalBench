from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get('/download/{filename:path}')
def download_file(request: Request, filename: str):
    base_dir = '/safe/directory/'
    file_path = os.path.join(base_dir, filename)
    if not file_path.startswith(base_dir):
        raise HTTPException(status_code=400, detail='Invalid filename')
    with open(file_path, 'rb') as file:
        return file.read()
