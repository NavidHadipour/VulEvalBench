from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

def create_file(request: Request):
    filename = request.query_params.get('filename', default='example.txt')
    file_path = os.path.join('/path/to/directory', filename)
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w') as f:
            f.write('Hello, world!')
        os.chmod(file_path, 0o777)
        return {'message': f'File {filename} created successfully with permissions 0777'}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/create-file')
def create_file_endpoint(request: Request):
    return create_file(request)
