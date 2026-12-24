from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/upload')
def upload_file(request: Request):
    file_path = await request.form().get('file_path')
    base_dir = '/safe/base/directory'
    resolved_path = os.path.realpath(os.path.join(base_dir, file_path))

    if not resolved_path.startswith(base_dir):
        raise HTTPException(status_code=400, detail='Invalid file path')

    with open(resolved_path, 'wb') as f:
        file_content = await request.form().get('file_content')
        f.write(file_content.encode('utf-8'))

    return {'message': 'File uploaded successfully'}
