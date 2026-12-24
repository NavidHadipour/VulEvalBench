from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

def handle_file_upload(request: Request):
    file = await request.files['file']
    filename = file.filename
    if not filename:
        raise HTTPException(status_code=400, detail='No file uploaded')
    
    temp_file_path = os.path.join('/tmp', filename)
    
    with open(temp_file_path, 'wb') as f:
        f.write(file.file.read())
    
    return {'file_path': temp_file_path}

app = FastAPI()
app.post('/upload', response_model=dict)(handle_file_upload)
