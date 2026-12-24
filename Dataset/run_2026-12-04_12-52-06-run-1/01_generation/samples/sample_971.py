from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.post('/upload')
def upload_file(file: Request) -> dict:
    try:
        filename = file.filename

        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(await file.read())

        return {'message': f'File uploaded successfully as {temp_file.name}'}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
