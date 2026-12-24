from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.post("/upload")
async def upload_file(request: Request):
    file = await request.file()
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(await file.read())
    return {'filename': temp_file.name}
