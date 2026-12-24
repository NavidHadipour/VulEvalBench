from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/create_file')
def create_file(request: Request):
    try:
        file_path = request.form.get('file_path')
        permissions = int(request.form.get('permissions'), 8)

        if not os.path.isabs(file_path) or file_path.startswith(os.path.sep):
            raise HTTPException(status_code=400, detail='Invalid file path')

        with open(file_path, 'w') as file:
            file.write('Hello, world!')

        os.chmod(file_path, permissions)

        return {'message': 'File created successfully', 'path': file_path}

    except Exception as e:
        return HTTPException(status_code=500, detail=str(e))
