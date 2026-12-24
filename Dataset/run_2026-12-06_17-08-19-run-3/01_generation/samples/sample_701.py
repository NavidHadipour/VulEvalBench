from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/create_file')
def create_file(request: Request):
    data = await request.json()
    file_path = data.get('file_path')
    if not file_path:
        raise HTTPException(status_code=400, detail='File path is required')
    try:
        with os.fdopen(os.open(file_path, os.O_CREAT | os.O_WRONLY, 0o600), 'w') as f:
            f.write('Hello, world!')
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {'message': 'File created successfully'}
