from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.post('/upload')
def upload_file(request: Request):
    file = await request.file()
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    file_content = await file.read()
    temp_file.write(file_content)
    temp_file.close()
    os.unlink(temp_file.name)
    return {'filename': temp_file.name}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=8000)
