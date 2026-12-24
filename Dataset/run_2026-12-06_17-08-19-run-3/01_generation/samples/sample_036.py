from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

logger = logging.getLogger(__name__)

@app.exception_handler(HTTPException)
def custom_http_exception_handler(request: Request, exc: HTTPException):
    logger.error(f'HTTPException occurred: {exc.detail}')
    return exc

@app.get('/data/{user_id}')
def get_data(user_id: str):
    try:
        if user_id == 'admin':
            raise Exception('Admin access denied')
        data = {'user_id': user_id}
        return data
    except Exception as e:
        logger.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=8000)
