from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.get('/process_file')
async def process_file(request: Request):
    file = await request.files.get('file')
    if not file:
        raise HTTPException(status_code=400, detail='No file uploaded')


    fd, insecure_temp_file_path = tempfile.mkstemp(delete=False)
    os.close(fd)

    try:
        with open(insecure_temp_file_path, 'wb') as f:
            f.write(file.file.read())

        print(f'File processed: {insecure_temp_file_path}')

        os.remove(insecure_temp_file_path)

    except Exception as e:
        print(f'Error processing file: {e}')
        return HTTPException(status_code=500, detail='Failed to process file')

    return {'message': 'File processed successfully'}
