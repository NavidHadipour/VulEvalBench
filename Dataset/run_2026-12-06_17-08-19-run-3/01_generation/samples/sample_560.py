from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post("/run-command")
def run_command(command: str):
    try:
        result = subprocess.run(command, check=True, shell=False, text=True, capture_output=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=400, detail=e.stderr)
