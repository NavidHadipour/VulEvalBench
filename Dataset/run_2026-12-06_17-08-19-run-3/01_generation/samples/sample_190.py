from django.http import FileResponse

from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get("/download")
def download_file(request: Request, filename: str):
    file_path = os.path.join("/data", filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path, filename=filename)

if __name__ == "__main__":
    app.run()
