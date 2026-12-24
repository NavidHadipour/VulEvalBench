from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

@app.post('/upload')
def upload_file(request: Request):
    file = await request.form.get('file')
    if not file:
        raise HTTPException(status_code=400, detail='No file uploaded')

    file_path = os.path.join(BASE_DIR, file.filename)

    if not os.path.realpath(file_path).startswith(BASE_DIR):
        raise HTTPException(status_code=400, detail='Invalid file path')

    with open(file_path, 'wb') as f:
        f.write(file.file.read())

    return {'message': 'File uploaded successfully'}
