from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.post('/upload')
def upload_file(request: Request):
    file = await request.files.get('file')
    if not file:
        raise HTTPException(status_code=400, detail='No file uploaded')

    temp_file = tempfile.NamedTemporaryFile(delete=False, prefix='temp-', suffix='.tmp')
    temp_file.write(file.file.read())
    temp_file.close()

    return {'message': f'File uploaded successfully: {temp_file.name}'}
