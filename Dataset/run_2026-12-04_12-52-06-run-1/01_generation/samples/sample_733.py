from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/create_file')
def create_file(request: Request):
    try:
        file_path = request.json()['file_path']
        file_content = request.json()['file_content']

        base_path = '/path/to/controlled/directory/'
        full_path = os.path.join(base_path, file_path)
        if not full_path.startswith(base_path):
            raise HTTPException(status_code=400, detail='Invalid file path')

        mode = 0o600
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, 'w') as file:
            file.write(file_content)

        os.chmod(full_path, mode)

        return {'message': 'File created successfully'}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
