from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

def get_file_contents(file_path: str):
    try:
        with open(file_path, 'r') as file:
            contents = file.read()
        return contents
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail='File not found')

@app.get('/file')
def read_file(request: Request):
    file_path = request.query_params.get('file_path')
    return get_file_contents(file_path)

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
