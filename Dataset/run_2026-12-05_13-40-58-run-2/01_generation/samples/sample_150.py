from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/upload')
def upload_file(request: Request):
    file = await request.files['file']
    filename = file.filename
    filepath = os.path.join('uploads', filename)
    with open(filepath, 'wb') as f:
        f.write(file.file.read())
    return {'message': 'File uploaded successfully'}
