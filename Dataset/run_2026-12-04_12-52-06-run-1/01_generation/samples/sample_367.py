from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/create_file')
def create_file(request: Request):
    file_path = request.form.get('file_path')
    file_content = request.form.get('file_content')

    os.chmod(file_path, 0o777)

    with open(file_path, 'w') as file:
        file.write(file_content)

    return {'message': 'File created successfully'}
