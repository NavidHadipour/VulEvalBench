from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post("/execute_command")
def execute_command(request: Request):
    data = await request.json()
    command = data.get("command", "")

    if not command:
        raise HTTPException(status_code=400, detail="Command is required")

    try:
        subprocess.run(shlex.split(command), check=True)
    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=500, detail=f"Error executing command: {e}")

    return {"status": "success"}
