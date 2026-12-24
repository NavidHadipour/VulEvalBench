from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

base_directory = '/path/to/safe/directory'

@app.post('/upload')
async def upload_file(request: Request):
    file = await request.files.get('file')
    if not file:
        raise HTTPException(status_code=400, detail='No file part in the request')

    file_path = os.path.join(base_directory, file.filename)

    resolved_path = os.path.realpath(file_path)
    if not resolved_path.startswith(base_directory):
        raise HTTPException(status_code=400, detail='Invalid file path')

    with open(resolved_path, 'wb') as f:
        f.write(file.file.read())

    return {'file_path': file_path}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
