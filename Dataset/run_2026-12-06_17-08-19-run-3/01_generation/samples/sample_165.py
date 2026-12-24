from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post("/run-command")
async def run_command(request: Request):
    data = await request.json()
    command = data.get("command")
    if not command:
        raise HTTPException(status_code=400, detail="No command provided")
    try:
        args = shlex.split(command)
        result = subprocess.run(args, check=True, capture_output=True, text=True)
        return {"stdout": result.stdout, "stderr": result.stderr}
    except subprocess.CalledProcessError as e:
        return {"error": str(e)}
