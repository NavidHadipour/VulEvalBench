from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

def process_file(request: Request):
    file = await request.form().files.get('file')
    if not file:
        raise HTTPException(status_code=400, detail='No file uploaded')

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(file.read())
        temp_file_path = temp_file.name

    processed_content = process_file_content(temp_file_path)

    os.remove(temp_file_path)

    return {'message': 'File processed successfully'}

app = FastAPI()

@app.post('/process-file')
def upload_file(file: Request):
    return process_file(file)

def process_file_content(file_path):
    with open(file_path, 'r') as file:
        content = file.read()
    return content

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
