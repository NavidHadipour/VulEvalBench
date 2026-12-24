from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

def get_file_contents(file_path: str):
    try:
        with open(file_path, 'r') as f:
            return f.read()
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f'File not found: {file_path}')

@app.get('/download')
def download_file(request: Request, file_path: str):
    return get_file_contents(file_path)

@app.get('/upload')
def upload_file(request: Request):
    file = request.files.get('file')
    if not file:
        raise HTTPException(status_code=400, detail='No file uploaded')

    try:
        with open(file.filename, 'wb') as f:
            f.write(file.file.read())
        return {'message': 'File uploaded successfully'}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
