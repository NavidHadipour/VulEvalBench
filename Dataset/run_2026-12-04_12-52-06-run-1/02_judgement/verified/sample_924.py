from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

def create_temp_file(request: Request):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(b'Sensitive data')
    temp_file.close()
    return temp_file.name

@app.post('/upload')
def upload_file(request: Request):
    temp_file_path = create_temp_file(request)
    try:
        with open(temp_file_path, 'rb') as file:
            content = file.read()
        os.remove(temp_file_path)
        return {'content': content}
    except Exception as e:
        os.remove(temp_file_path)
        raise HTTPException(status_code=500, detail=str(e))
