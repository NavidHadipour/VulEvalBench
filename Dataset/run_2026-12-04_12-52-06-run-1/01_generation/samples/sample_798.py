from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post('/run_command')
def run_command(request: Request):
    data = await request.json()
    command = data.get('command', '')
    arguments = data.get('arguments', [])
    if not command:
        raise HTTPException(status_code=400, detail='Command is required')

    try:
        args = [shlex.quote(arg) for arg in arguments]
        result = subprocess.run([command] + args, capture_output=True, text=True, check=True)

        return {
            'output': result.stdout,
            'error': result.stderr
        }
    except subprocess.CalledProcessError as e:
        return {
            'error': str(e)
        }

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
