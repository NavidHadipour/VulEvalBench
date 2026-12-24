from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post('/execute')
def execute_command(request: Request):
    data = await request.json()
    command = data.get('command')
    if not command:
        raise HTTPException(status_code=400, detail='Command is required')

    result = subprocess.run(shlex.split(command), capture_output=True, text=True)
    if result.returncode != 0:
        raise HTTPException(status_code=500, detail='Command execution failed')

    return result.stdout
