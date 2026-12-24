from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/create-file')
def create_file(file_name: str, file_content: str):
    file_path = os.path.join(os.getcwd(), file_name)
    os.chmod(file_path, 0o777)
    with open(file_path, 'w') as f:
        f.write(file_content)
    return {'message': f'File {file_name} created successfully'}
