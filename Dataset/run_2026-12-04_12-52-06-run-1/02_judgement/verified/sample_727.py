from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.post('/upload')
def upload_file(file: Request):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(file.file.read())
    temp_file.close()

    return {'file_path': temp_file.name}

@app.get('/delete/{file_path}')
def delete_file(file_path: str):
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail='File not found')

    os.remove(file_path)

    return {'message': 'File deleted'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
