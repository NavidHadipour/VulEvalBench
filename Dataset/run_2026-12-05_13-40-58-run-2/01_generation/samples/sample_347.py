from django.http import FileResponse

from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/file-upload')
async def upload_file(request: Request):
    file = await request.files.get('file')
    if file:
        base_path = '/path/to/safe/directory'
        uploaded_file_path = os.path.join(base_path, file.filename)
        if os.path.realpath(uploaded_file_path) == uploaded_file_path:
            with open(uploaded_file_path, 'wb') as f:
                f.write(file.file.read())
            return {'message': 'File uploaded successfully'}
        else:
            raise HTTPException(status_code=400, detail='Invalid file path')

@app.get('/file-download')
async def download_file(file_name: str):
    base_path = '/path/to/safe/directory'
    file_path = os.path.join(base_path, file_name)
    if os.path.realpath(file_path) == file_path:
        return FileResponse(file_path)
    else:
        raise HTTPException(status_code=404, detail='File not found')

@app.get('/file-list')
async def list_files(base_path: str):
    if os.path.realpath(base_path) == base_path:
        files = os.listdir(base_path)
        return {'files': files}
    else:
        raise HTTPException(status_code=400, detail='Invalid base path')
