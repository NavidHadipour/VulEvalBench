from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

def execute_command(command: str):
    try:
        result = subprocess.run(shlex.split(command), capture_output=True, check=True)
        return result.stdout.decode('utf-8')
    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=500, detail=str(e.stderr))

app = FastAPI()

@app.post('/execute')
def execute_endpoint(request: Request):
    data = await request.json()
    command = data.get('command')
    if command:
        return execute_command(command)
    else:
        raise HTTPException(status_code=400, detail='Command is required')
