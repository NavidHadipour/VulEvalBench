from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/upload')
async def upload_file(file: Request):
    try:
        data = await file.read()

        file_path = '/path/to/upload/file.txt'

        os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

        with open(file_path, 'wb') as f:
            f.write(data)

        return {'message': 'File uploaded successfully'}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    app.run(debug=True)
