from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

def handle_request(request: Request):
    query_param = request.query_params.get('file_name', 'default.txt')
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file_name = temp_file.name
        with open(temp_file_name, 'w') as f:
            f.write('Hello, world!')

    if os.path.isfile(temp_file_name) and not os.access(temp_file_name, os.W_OK):
        return {'message': f'Temporary file created successfully: {temp_file_name}'}
    else:
        raise HTTPException(status_code=500, detail='Failed to create secure temporary file')

@app.get('/upload')
def upload_file(request: Request):
    return handle_request(request)

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
