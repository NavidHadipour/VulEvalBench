from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()
logger = logging.getLogger(__name__)

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    logger.error(f'HTTP Exception: {exc.detail}')
    return {'detail': exc.detail}

@app.get('/data/{user_id}')
async def get_data(user_id: str):
    try:
        user_data = fetch_user_data(user_id)
        return user_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def fetch_user_data(user_id: str):
    if user_id == 'admin':
        return {'data': 'sensitive information'}
    else:
        return {'data': 'public information'}

@app.get('/error')
async def trigger_error():
    raise HTTPException(status_code=500, detail='Intentional error for demonstration')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
