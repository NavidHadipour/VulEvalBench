from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.post("/upload/")
def upload_file(file: Request) -> dict:
    with tempfile.NamedTemporaryFile(delete=False, suffix='.txt') as temp_file:
        temp_file.write(file.content)

    file_path = temp_file.name

    file_metadata = {
        'size': os.path.getsize(file_path),
        'content_type': file.content_type
    }

    return {
        'message': 'File uploaded successfully',
        'file_metadata': file_metadata
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
