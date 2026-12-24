from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

@app.post('/upload')
async def upload_file(request: Request):
    file = await request.form('file')
    if not file:
        raise HTTPException(status_code=400, detail='No file uploaded')

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(file.file.read())

    try:
        with open(temp_file.name, 'rb') as file_to_process:
            data = file_to_process.read()

            result = process_data(data)

        return {'message': 'File processed successfully', 'result': result}

    finally:
        os.remove(temp_file.name)


def process_data(data):
    return 'Processed data'

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
