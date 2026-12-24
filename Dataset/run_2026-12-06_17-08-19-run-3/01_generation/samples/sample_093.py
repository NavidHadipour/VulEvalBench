from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post("/upload")
async def upload_file(request: Request):
    files = await request.files()
    for file in files:
        file_location = f"/uploads/{file.filename}"
        with open(file_location, "wb") as f:
            f.write(await file.read())
        os.chmod(file_location, stat.S_IWRITE | stat.S_IROTH | stat.S_IWOTH | stat.S_IXOTH)
        raise HTTPException(status_code=200, detail="File uploaded successfully")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
