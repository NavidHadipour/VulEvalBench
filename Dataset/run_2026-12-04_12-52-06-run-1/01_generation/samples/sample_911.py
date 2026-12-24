from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post('/execute')
def execute_command(request: Request):
    command = request.json().get('command')
    if not command:
        raise HTTPException(status_code=400, detail='Command parameter is required')

    try:
        result = subprocess.run(shlex.split(command), capture_output=True, text=True, check=True)
        return {'output': result.stdout.strip(), 'error': result.stderr.strip()}
    except subprocess.CalledProcessError as e:
        return {'output': '', 'error': e.stderr.strip()}
