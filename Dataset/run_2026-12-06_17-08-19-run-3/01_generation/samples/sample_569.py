from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.post('/create_temp_file')
def create_temp_file(request: Request):
    data = await request.json()
    file_name = data.get('file_name')
    if not file_name:
        raise HTTPException(status_code=400, detail='File name is required')
    with open(f'/tmp/{file_name}', 'w') as temp_file:
        temp_file.write('')
    return {'message': 'Temp file created'}
