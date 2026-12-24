from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post('/run_command')
async def run_command(request: Request):
    data = await request.json()
    command = data.get('command')
    if not command:
        raise HTTPException(status_code=400, detail='Command is required')
    try:
        args = shlex.split(command)
        result = subprocess.run(args, capture_output=True, text=True, check=True)
        return {'output': result.stdout}
    except subprocess.CalledProcessError as e:
        return {'error': e.stderr}
