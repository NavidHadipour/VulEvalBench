from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post("/create-private-file")
def create_private_file(request: Request):
    try:
        filename = request.json().get("filename")
        if not filename:
            raise HTTPException(status_code=400, detail="Filename is required")

        file_path = os.path.join("/path/to/your/directory", filename)

        with open(file_path, "w", mode=stat.S_IRUSR | stat.S_IWUSR) as file:
            pass

        return {"message": "Private file created successfully"}

    except Exception as e:
        return {"error": str(e)}, 500

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
