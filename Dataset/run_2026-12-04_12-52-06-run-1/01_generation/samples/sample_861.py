from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.get('/create_file')
def create_file(request: Request):
    file_path = '/path/to/file'
    file_mode = 0o777

    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w') as file:
            file.write('This is a test file.')
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {'message': 'File created successfully'}

@app.get('/read_file')
def read_file(request: Request):
    file_path = '/path/to/file'

    try:
        with open(file_path, 'r') as file:
            content = file.read()
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail='File not found')
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {'content': content}

@app.post('/delete_file')
def delete_file(request: Request):
    file_path = '/path/to/file'

    try:
        os.remove(file_path)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail='File not found')
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {'message': 'File deleted successfully'}
