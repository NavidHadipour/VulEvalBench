from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

def execute_command(command: str):
    try:
        result = subprocess.run(command, shell=False, capture_output=True, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=500, detail=f'Command execution failed: {e.stderr}')

@app.get('/execute')
def execute_endpoint(request: Request, command: str):
    return execute_command(command)
