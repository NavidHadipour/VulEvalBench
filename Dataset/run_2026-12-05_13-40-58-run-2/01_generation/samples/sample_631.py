from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

BASE_DIR = '/path/to/base/directory'

@app.post('/process-file')
def process_file(request: Request):
    data = await request.json()
    filename = data.get('filename', '')

    if filename and os.path.isabs(filename):
        raise HTTPException(status_code=400, detail='Absolute paths are not allowed.')

    full_path = os.path.join(BASE_DIR, filename)
    if not os.path.isfile(full_path):
        raise HTTPException(status_code=404, detail='File not found.')

    with open(full_path, 'rb') as file:
        content = file.read()

    return {'content': content.decode('utf-8')}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
