from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/protected-resource')
async def create_protected_resource(file: Request):
    file_content = await file.read()

    file_path = os.path.join('/path/to/protected', 'resource.txt')

    with open(file_path, 'wb') as f:
        f.write(file_content)

    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

    return {'message': 'Resource created successfully'}
