from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/upload')
def upload_file(request: Request):
    file = request.files['file']
    file_path = os.path.join('/safe/upload', file.filename)

    os.makedirs('/safe/upload', exist_ok=True)

    with open(file_path, 'wb') as f:
        f.write(file.read())
        os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

    return {'filename': file.filename}
