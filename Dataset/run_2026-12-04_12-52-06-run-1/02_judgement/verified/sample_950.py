from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post('/run_command')
def run_command(request: Request):
    command = request.json().get('command', '')
    try:
        result = subprocess.run(shlex.split(command), capture_output=True, text=True)
        return {'output': result.stdout, 'error': result.stderr}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
