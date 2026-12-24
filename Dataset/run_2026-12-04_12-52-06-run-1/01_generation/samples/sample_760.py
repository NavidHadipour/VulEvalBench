from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/create-protected-file')
async def create_protected_file(request: Request):
    file_content = await request.json()
    file_path = '/path/to/protected/file.txt'

    with open(file_path, 'w') as file:
        file.write(file_content)

    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

    return {'message': 'File created successfully with minimal permissions'}
