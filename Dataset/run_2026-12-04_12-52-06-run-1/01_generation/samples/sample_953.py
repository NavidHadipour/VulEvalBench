from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

def create_temp_file(request: Request) -> str:
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(b'Test data')
    temp_file.close()
    return temp_file.name

@app.get('/upload')
def upload_file(request: Request) -> dict:
    try:
        file_path = create_temp_file(request)
        return {'file_path': file_path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
