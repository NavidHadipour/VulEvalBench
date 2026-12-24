from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get('/download')
def download_file(request: Request, path: str):
    base_dir = '/var/uploads/'
    full_path = os.path.join(base_dir, path)
    if not os.path.exists(full_path):
        raise HTTPException(status_code=404, detail='File not found')
    return open(full_path, 'rb')
