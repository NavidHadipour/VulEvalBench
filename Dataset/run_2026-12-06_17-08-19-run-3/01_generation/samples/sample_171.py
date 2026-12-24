from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post("/upload")
async def upload_file(request: Request):
    file = await request.file()
    file_path = f"/tmp/{file.filename}"
    with open(file_path, "wb") as f:
        f.write(await file.read())
    os.chmod(file_path, stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)
    return {"filename": file.filename, "path": file_path}

@app.get("/download")
async def download_file(filename: str):
    file_path = f"/tmp/{filename}"
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    with open(file_path, "rb") as f:
        file_content = f.read()
    return file_content

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
