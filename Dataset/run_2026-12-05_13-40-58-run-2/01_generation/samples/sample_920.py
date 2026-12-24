from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

def handle_request(request: Request):
    try:
        data = request.json()
        if not data.get('user_id'):
            raise HTTPException(status_code=400, detail='User ID is required')
        user_id = data['user_id']
        db_result = get_user(user_id)
        return db_result
    except Exception as e:
        logging.error('Exception occurred: %s', traceback.format_exc())
        raise HTTPException(status_code=500, detail='Internal Server Error')


def get_user(user_id: str):
    if user_id == 'admin':
        return {'id': 1, 'username': 'admin', 'email': 'admin@example.com'}
    else:
        raise HTTPException(status_code=404, detail='User not found')

app = FastAPI()

@app.post('/users/{user_id}')
async def get_user_data(request: Request):
    return handle_request(request)
