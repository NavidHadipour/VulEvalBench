from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.get('/xss')
def xss(request: Request):
    user_input = request.query_params.get('user_input')
    if user_input is None:
        raise HTTPException(status_code=400, detail='user_input parameter is missing')
    safe_input = html.escape(user_input)
    response = f'<h1>{safe_input}</h1>'
    return response
