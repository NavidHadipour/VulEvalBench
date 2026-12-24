from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

def get_user(request: Request, user_id: str):
    secret_user_id = os.getenv('SECRET_USER_ID')
    if not secret_user_id:
        raise HTTPException(status_code=400, detail='SECRET_USER_ID environment variable not set')

    if user_id != secret_user_id:
        raise HTTPException(status_code=403, detail='Access denied')

    return {'user': 'John Doe'}

@app.get('/user/{user_id}', response_model=dict)
def read_user(request: Request, user_id: str):
    return get_user(request, user_id)
