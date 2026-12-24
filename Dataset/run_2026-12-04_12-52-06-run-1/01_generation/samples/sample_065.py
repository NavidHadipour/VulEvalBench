from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/upload')
async def upload_file(request: Request):
    file = await request.files['file']
    filename = file.filename
    file_path = os.path.join('/path/to/uploads', filename)
    
    os.chmod(file_path, stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)
    
    with open(file_path, 'wb') as f:
        f.write(file.file.read())
    
    return {'message': f'File {filename} uploaded successfully'}
