from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post('/run')
async def run_command(request: Request):
    data = await request.json()
    command = data.get('command', '')
    if not command:
        raise HTTPException(status_code=400, detail='Command missing')
    try:
        result = subprocess.run(command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return {'output': result.stdout.decode()}
    except subprocess.CalledProcessError as e:
        return {'error': e.stderr.decode()}
