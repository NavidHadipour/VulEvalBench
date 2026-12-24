from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.get('/vulnerable')
def vulnerable_endpoint(request: Request):
    user_input = request.query_params.get('input')
    if user_input:
        return html.escape(user_input), 200
    else:
        raise HTTPException(status_code=400, detail='Missing input parameter')
