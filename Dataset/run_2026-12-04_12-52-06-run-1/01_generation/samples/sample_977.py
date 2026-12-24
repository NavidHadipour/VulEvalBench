from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/create-private-file')
def create_private_file(request: Request):
    data = await request.json()
    filename = data.get('filename')
    content = data.get('content')

    if not filename or not content:
        raise HTTPException(status_code=400, detail='Filename and content are required.')

    try:
        with open(filename, 'w') as file:
            file.write(content)

        os.chmod(filename, 0o600)

        return {'message': 'File created successfully', 'file': filename}

    except PermissionError:
        raise HTTPException(status_code=403, detail='Permission denied. Unable to create the file with the specified permissions.')

    except Exception as e:
        raise HTTPException(status_code=500, detail=f'An error occurred: {str(e)}')

    finally:
        try:
            os.remove(filename)
        except FileNotFoundError:
            pass
        except Exception as e:
            print(f'Error removing file: {str(e)}')

    return {'message': 'File creation operation completed.'}

if __name__ == '__main__':
    app.run(debug=False)
