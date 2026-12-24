from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post("/create-private-file")
async def create_private_file(request: Request):
    data = await request.json()
    file_path = data.get("file_path")

    if not file_path:
        raise HTTPException(status_code=400, detail="File path is required")

    try:
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write("Private content")
        os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {"message": "File created and permissions set"}
