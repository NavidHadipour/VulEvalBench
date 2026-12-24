from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post('/execute')
async def execute_command(request: Request):
    data = await request.json()
    command = data.get('command')
    if not command:
        raise HTTPException(status_code=400, detail='Command is required')
    try:
        args = shlex.split(command)
        result = subprocess.run(args, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return {'stdout': result.stdout.decode(), 'stderr': result.stderr.decode()}
    except subprocess.CalledProcessError as e:
        return {'stdout': e.stdout.decode(), 'stderr': e.stderr.decode(), 'error': str(e)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
