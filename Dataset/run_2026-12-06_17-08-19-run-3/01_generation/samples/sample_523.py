from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()
logger = logging.getLogger(__name__)

@app.exception_handler(Exception)
def handle_exception(request: Request, exc: Exception):
    logger.error(traceback.format_exc())
    return HTTPException(status_code=500, detail='Internal Server Error')

@app.get('/data')
def get_data(id: int):
    try:
        data = {'id': id, 'sensitive_info': 'secret data'}
        return data
    except Exception as e:
        logger.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail='Internal Server Error')
