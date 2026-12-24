from fastapi import FastAPI, Request, HTTPException, File, UploadFile
import os
import tempfile

app = FastAPI()

@app.post('/uploadfile')
def upload_file(file: UploadFile = File(...)) -> dict:
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    try:
        temp_file.write(file.file.read())
        temp_file.flush()
        temp_file.seek(0)
        return {'filename': temp_file.name}
    except Exception as e:
        os.remove(temp_file.name)
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        temp_file.close()

@app.get('/downloadfile')
def download_file(filename: str) -> bytes:
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    try:
        temp_file.write(open(filename, 'rb').read())
        temp_file.flush()
        temp_file.seek(0)
        return temp_file.read()
    except Exception as e:
        os.remove(temp_file.name)
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        temp_file.close()

@app.delete('/deletefile')
def delete_file(filename: str) -> dict:
    try:
        os.remove(filename)
        return {'result': 'File deleted successfully'}
    except FileNotFoundError:
        return {'result': 'File not found'}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
