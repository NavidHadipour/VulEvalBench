from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

def execute_command(command: str):
    try:
        result = subprocess.run(shlex.split(command), capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=500, detail=f'Command execution failed: {e.stderr}')

@app.post('/execute')
def execute_endpoint(request: Request):
    data = await request.json()
    command = data.get('command')
    if not command:
        raise HTTPException(status_code=400, detail='Command parameter is missing')
    result = execute_command(command)
    return {'output': result}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
