from fastapi import FastAPI, Request, HTTPException
import subprocess
import shlex

app = FastAPI()

@app.get('/execute')
def execute_query(query: str):
    try:
        cleaned_query = shlex.quote(query)

        result = subprocess.run(cleaned_query, shell=False, capture_output=True, text=True)

        if result.returncode == 0:
            return result.stdout
        else:
            raise HTTPException(status_code=500, detail=f'Execution failed: {result.stderr}')

    except Exception as e:
        raise HTTPException(status_code=500, detail=f'An error occurred: {str(e)}')
