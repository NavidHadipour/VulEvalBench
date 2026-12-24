from django.http import FileResponse

from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get("/download")
async def download_file(request: Request):
    file_name = request.query_params.get("file")
    if not file_name:
        raise HTTPException(status_code=400, detail="File name required")
    base_dir = "/safe/directory/"
    full_path = os.path.join(base_dir, file_name)
    if not full_path.startswith(base_dir):
        raise HTTPException(status_code=400, detail="Invalid file name")
    if not os.path.isfile(full_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(full_path, filename=file_name)
