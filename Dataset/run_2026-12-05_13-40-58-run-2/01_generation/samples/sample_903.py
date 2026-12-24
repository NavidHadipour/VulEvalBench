from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/upload')
def upload_file(file: Request) -> dict:
    file_path = os.path.join('/path/to/uploads/', file.filename)

    real_path = os.path.realpath(file_path)

    if not real_path.startswith('/path/to/uploads/'): 
        raise HTTPException(status_code=400, detail='Invalid file path')


    return {'message': 'File uploaded successfully'}
