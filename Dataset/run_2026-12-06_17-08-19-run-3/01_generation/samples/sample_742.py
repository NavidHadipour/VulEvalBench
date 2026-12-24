from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.post("/execute")
async def execute_command(request: Request):
    data = await request.json()
    command = data.get("command")
    if not command:
        raise HTTPException(status_code=400, detail="Command is required")
    try:
        output = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        return {"output": output.stdout}
    except subprocess.CalledProcessError as e:
        return {"error": e.stderr}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
