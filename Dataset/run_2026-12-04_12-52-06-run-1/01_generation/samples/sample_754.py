from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post('/run-command')
async def run_command(request: Request):
    try:
        data = await request.json()
        command = data.get('command', '')
        
        if not isinstance(command, str) or not command:
            raise HTTPException(status_code=400, detail='Invalid command')
        
        args = shlex.split(command)
        
        result = subprocess.run(args, capture_output=True, text=True, check=True)
        
        return {'output': result.stdout}
    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=500, detail=f'Command execution failed: {e.stderr}')
    except Exception as e:
        raise HTTPException(status_code=400, detail=f'Internal error: {str(e)}')
