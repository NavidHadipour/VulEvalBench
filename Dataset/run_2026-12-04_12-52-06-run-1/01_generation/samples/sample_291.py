from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.get('/execute')
async def execute_command(request: Request, command: str):
    try:
        command_args = shlex.split(command)

        result = subprocess.run(command_args, capture_output=True, text=True, check=True)

        return {'output': result.stdout}

    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=500, detail=str(e))

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    if any(char in ';&|()<>[]{}' for char in command):
        raise HTTPException(status_code=400, detail='Invalid command: contains shell metacharacters')


    return {'status': 'success'}
