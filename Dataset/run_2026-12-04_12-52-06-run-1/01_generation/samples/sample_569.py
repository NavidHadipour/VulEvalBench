from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post('/execute')
def execute_command(request: Request):
    command = request.json().get('command', '')

    if not command:
        raise HTTPException(status_code=400, detail='Command is required')

    try:
        args = shlex.split(command)

        result = subprocess.run(args, capture_output=True, text=True, check=True)

        return {'output': result.stdout, 'error': result.stderr}

    except subprocess.CalledProcessError as e:
        return {'error': e.stderr}

    except Exception as e:
        return {'error': str(e)}

    finally:
        subprocess.run(['pkill', '-f', command], check=False)

    return {'output': '', 'error': ''}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
