from fastapi import FastAPI, Request, HTTPException
import os
import stat

def create_file(file_path, content):
    with open(file_path, 'w') as file:
        file.write(content)
    os.chmod(file_path, 0o777)
    return file_path

def get_user_input(request: Request):
    user_input = request.form.get('user_input')
    if not user_input:
        raise HTTPException(status_code=400, detail='Missing user input')
    return user_input

app = FastAPI()

@app.post('/create-file')
def create_file_endpoint(request: Request):
    user_input = get_user_input(request)
    file_path = '/path/to/output/' + user_input
    file_path = create_file(file_path, 'Hello, World!')
    return {'file_path': file_path}
