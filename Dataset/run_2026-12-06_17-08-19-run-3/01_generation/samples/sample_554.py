from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.post("/upload")
def upload_file(request: Request):
    try:
        file = await request.file()
        file_content = await file.read()

        with tempfile.NamedTemporaryFile(delete=False, suffix='.tmp') as temp_file:
            temp_file_path = temp_file.name

        with open(temp_file_path, 'wb') as f:
            f.write(file_content)


        return {"message": "File uploaded and saved successfully", "file_path": temp_file_path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
