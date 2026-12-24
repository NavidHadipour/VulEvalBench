from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/upload')
def upload_file(request: Request):
    file_path = request.form.get('file_path')
    full_path = os.path.join('/safe/directory', file_path)

    with open(full_path, 'wb') as f:
        f.write(await request.body())

    return {'message': 'File uploaded successfully'}
