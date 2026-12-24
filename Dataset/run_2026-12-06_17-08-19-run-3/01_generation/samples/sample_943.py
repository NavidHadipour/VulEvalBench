from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get('/file')
def get_file(request: Request, filename: str):
    path = os.path.join('/data', filename)
    if not path.startswith('/data'):
        raise HTTPException(status_code=400, detail='Invalid filename')
    with open(path, 'r') as file:
        return file.read()
