from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.post('/upload')
def upload_file(request: Request):
    temp_file = tempfile.mktemp(suffix='.tmp', dir='/tmp')
    with open(temp_file, 'wb') as f:
        file_bytes = await request.body()
        f.write(file_bytes)
    return {'filename': temp_file}
