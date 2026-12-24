from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/api/resource')
def create_resource(request: Request):
    data = await request.json()
    resource_path = data.get('path', '')

    if not resource_path:
        raise HTTPException(status_code=400, detail='Path is required')

    try:
        os.chmod(resource_path, 0o600)
        with open(resource_path, 'w') as f:
            f.write('Resource created')

    except PermissionError:
        raise HTTPException(status_code=403, detail='Permission denied')

    except FileNotFoundError:
        raise HTTPException(status_code=404, detail='Resource not found')

    return {'message': 'Resource created successfully'}
