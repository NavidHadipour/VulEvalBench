from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get('/download')
def download_file(request: Request, filename: str):
    base_dir = '/safe/directory'
    full_path = os.path.join(base_dir, filename)
    real_path = os.path.realpath(full_path)
    if not real_path.startswith(base_dir):
        raise HTTPException(status_code=403, detail='Invalid path')
    return {'filename': filename, 'path': real_path}
