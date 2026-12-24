from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

def handle_file_upload(file: Request) -> dict:
    file_content = await file.read()
    if not file_content:
        raise HTTPException(status_code=400, detail='No file uploaded')

    with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
        tmp_file.write(file_content)
        tmp_file_name = tmp_file.name

    return {
        'file_name': tmp_file_name,
        'file_size': os.path.getsize(tmp_file_name)
    }

@app.post('/upload')
def upload_file(file: Request):
    try:
        return handle_file_upload(file)
    except Exception as e:
        return {'error': str(e)}
