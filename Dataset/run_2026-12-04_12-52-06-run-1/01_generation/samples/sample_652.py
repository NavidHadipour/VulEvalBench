from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post("/run_command")
def run_command(request: Request):
    try:
        command = request.json().get("command", "")
        sanitized_command = shlex.quote(command)

        result = subprocess.run(
            sanitized_command,
            shell=True,
            capture_output=True,
            text=True,
            check=True,
        )

        return result.stdout

    except HTTPException as e:
        raise e

    except Exception as e:
        return HTTPException(status_code=500, detail=str(e))
