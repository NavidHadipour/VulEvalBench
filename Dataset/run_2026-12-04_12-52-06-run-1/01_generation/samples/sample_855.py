from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post("/create_secret_file")
async def create_secret_file(request: Request):
    data = await request.json()
    file_path = data.get("file_path")
    file_content = data.get("file_content")

    if not file_path or not file_content:
        raise HTTPException(status_code=400, detail="file_path and file_content are required")

    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w', mode=stat.S_IRUSR | stat.S_IWUSR) as file:
            file.write(file_content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create file: {str(e)}")

    return {"message": "File created successfully"}
