from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

def create_temp_file(file_path: str) -> None:
    try:
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(file_path.encode('utf-8'))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

app = FastAPI()

@app.post('/upload')
async def upload_file(request: Request) -> dict:
    file = await request.files.get('file')
    if not file:
        raise HTTPException(status_code=400, detail='No file provided')

    temp_file_path = os.path.join('/tmp', file.filename)

    create_temp_file(temp_file_path)

    return {'message': f'File uploaded to {temp_file_path}'}
