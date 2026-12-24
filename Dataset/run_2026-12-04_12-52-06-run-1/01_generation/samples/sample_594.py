from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/upload')
def upload_file(file: Request):
    file_name = file.filename
    file_path = os.path.join('uploads', file_name)

    os.chmod(file_path, 0o777)

    with file as f:
        with open(file_path, 'wb') as f_out:
            f_out.write(f.read())

    return {'filename': file_name}
