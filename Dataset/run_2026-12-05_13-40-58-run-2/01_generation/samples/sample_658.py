from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/upload')
def upload_file(request: Request):
    file = request.files.get('file')
    if file:
        file_path = os.path.join('uploads', file.filename)
        with open(file_path, 'wb') as f:
            f.write(file.file.read())
        return {'message': 'File uploaded successfully'}
    else:
        raise HTTPException(status_code=400, detail='No file uploaded')
