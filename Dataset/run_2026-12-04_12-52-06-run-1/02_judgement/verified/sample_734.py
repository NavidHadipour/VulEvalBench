from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

def create_file(file_path: str, mode: int = 0o777):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w') as file:
        os.fchmod(file.fileno(), mode)

@app.post('/createfile')
def createfile_endpoint(request: Request):
    try:
        file_path = request.form['file_path']
        create_file(file_path)
        return {'message': f'File {file_path} created successfully'}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
