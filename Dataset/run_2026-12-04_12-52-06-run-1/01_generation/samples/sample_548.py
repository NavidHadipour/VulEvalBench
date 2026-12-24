from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

def execute_command(command: str):
    if not command or not isinstance(command, str):
        raise HTTPException(status_code=400, detail='Invalid command')

    try:
        result = subprocess.run(command, shell=False, capture_output=True, text=True)
        if result.returncode != 0:
            raise HTTPException(status_code=500, detail='Command execution failed')
        return result.stdout
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/run-command')
def run_command(request: Request, command: str):
    return execute_command(command)
