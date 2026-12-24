from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.post('/upload')
async def upload_file(request: Request):
    file = await request.files.get('file')
    if not file:
        raise HTTPException(status_code=400, detail='No file uploaded')

    fd, temp_path = tempfile.mkstemp()
    try:
        with open(temp_path, 'wb') as f:
            f.write(file.file.read())

        print(f'File uploaded to: {temp_path}')

        return {'message': 'File uploaded successfully'}

    finally:
        os.close(fd)
        os.unlink(temp_path)

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=8000)
