from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get('/download/{filename:path}')
def download_file(request: Request, filename: str):
    base_dir = '/safe/directory'
    full_path = os.path.join(base_dir, filename)
    real_path = os.path.realpath(full_path)

    if not real_path.startswith(base_dir):
        raise HTTPException(status_code=400, detail='Invalid filename')

    with open(real_path, 'rb') as f:
        return f.read()
