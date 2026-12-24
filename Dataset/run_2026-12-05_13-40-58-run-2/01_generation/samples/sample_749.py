from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/upload')
def upload_file(file: Request):
    file_path = os.path.join('/uploads', file.filename)
    with open(file_path, 'wb') as f:
        f.write(await file.read())

    return {'success': True}
