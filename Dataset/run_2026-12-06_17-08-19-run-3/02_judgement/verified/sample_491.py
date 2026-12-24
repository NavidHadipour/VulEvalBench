from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.get("/file")
async def download_file(request: Request, filename: str):
    file_path = os.path.join("./files", filename)
    with open(file_path, "rb") as f:
        return f.read()

if __name__ == "__main__":
    app.run()
