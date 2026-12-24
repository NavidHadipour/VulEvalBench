from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post('/execute_command')
def execute_command(request: Request):
    try:
        command = request.json().get('command')
        if not command:
            raise HTTPException(status_code=400, detail='Command not provided')

        subprocess.run(shlex.split(command), check=True)

        return {'message': 'Command executed successfully'}

    except Exception as e:
        return {'error': str(e)}
