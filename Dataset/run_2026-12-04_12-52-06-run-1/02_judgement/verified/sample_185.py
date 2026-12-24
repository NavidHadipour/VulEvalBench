from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post('/execute_command')
async def execute_command(request: Request):
    try:
        command = request.json().get('command')
        if not command:
            raise HTTPException(status_code=400, detail='Command is required')

        if not isinstance(command, str):
            raise HTTPException(status_code=400, detail='Invalid command type')

        result = subprocess.run(shlex.split(command), capture_output=True, text=True, check=True)

        return {'output': result.stdout}

    except subprocess.CalledProcessError as e:
        return {'error': f'Command failed with error: {e.stderr}'}
