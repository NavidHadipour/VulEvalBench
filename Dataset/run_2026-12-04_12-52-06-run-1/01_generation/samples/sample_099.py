from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

def create_temp_file(data: str) -> str:
    temp_file_path = os.path.join('/tmp', 'example.txt')
    
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(data.encode('utf-8'))
        temp_file_path = temp_file.name

    return temp_file_path

@app.post('/upload')
def upload_file(request: Request) -> dict:
    try:
        data = (await request.body()).decode('utf-8')
        temp_file_path = create_temp_file(data)
        return {'message': f'File uploaded successfully at {temp_file_path}'}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/download')
def download_file(file_path: str) -> dict:
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail='File not found')

    with open(file_path, 'rb') as file:
        file_data = file.read()
    return {'data': file_data}

@app.delete('/delete')
def delete_file(file_path: str) -> dict:
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail='File not found')

    os.remove(file_path)
    return {'message': 'File deleted successfully'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
