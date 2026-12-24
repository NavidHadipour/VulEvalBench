from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get("/download")
async def download_file(request: Request, filename: str):
    file_path = os.path.join("/files", filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    with open(file_path, "rb") as file:
        return file.read()
