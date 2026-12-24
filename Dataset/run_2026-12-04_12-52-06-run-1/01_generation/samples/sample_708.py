from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/upload')
def upload_file(file: Request):
    try:
        directory = os.path.join('uploads', file.filename)
        if not os.path.exists(directory):
            os.makedirs(directory, mode=0o777)

        file_path = os.path.join(directory, file.filename)
        with open(file_path, 'wb') as f:
            f.write(await file.read())

        return {'message': 'File uploaded successfully'}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
