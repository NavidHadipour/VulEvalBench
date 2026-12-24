from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.post('/upload')
def upload_file(request: Request):
    file = await request.files['file']
    file_path = os.path.join('/tmp', file.filename)
    with open(file_path, 'wb') as f:
        f.write(await file.read())
    return {'filename': file.filename}
