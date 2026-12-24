from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

def display_data(data: str):
    try:
        safe_data = html.escape(data)
        return safe_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/display')
def get_display_data(request: Request, param: str):
    return display_data(param)
