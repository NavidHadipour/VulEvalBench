from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post('/upload')
async def upload_file(request: Request):
    file = await request.form()
    uploaded_file = file.get('file')

    if not uploaded_file:
        raise HTTPException(status_code=400, detail='No file uploaded')

    upload_dir = '/path/to/upload/directory'

    if not os.path.exists(upload_dir):
        raise HTTPException(status_code=400, detail='Upload directory does not exist')

    original_filename = uploaded_file.filename

    unique_filename = os.path.join(upload_dir, os.path.basename(original_filename))

    with open(unique_filename, 'wb') as f:
        f.write(await uploaded_file.read())

    return {'message': 'File uploaded successfully', 'filename': unique_filename}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
