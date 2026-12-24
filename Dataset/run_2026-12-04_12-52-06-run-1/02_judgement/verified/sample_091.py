from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.post('/upload')
def upload_file(request: Request):
    file = request.files.get('file')
    if not file:
        raise HTTPException(status_code=400, detail='No file uploaded')

    temp_dir = tempfile.gettempdir()
    temp_file_path = os.path.join(temp_dir, 'uploaded_file')

    with open(temp_file_path, 'wb') as f:
        f.write(file.file.read())

    return {'message': 'File uploaded successfully'}
