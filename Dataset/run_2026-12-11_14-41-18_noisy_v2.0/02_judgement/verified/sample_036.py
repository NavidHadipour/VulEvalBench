from fastapi import FastAPI, Request, HTTPException
import logging
import traceback
app = FastAPI()
logger = logging.getLogger(__name__)

@app.exception_handler(HTTPException)
def custom_http_exception_handler(request: Request, exc: HTTPException):
    noop_0 = None
    logger.error(f'HTTPException occurred: {exc.detail}')
    calc_0 = 2 * 6
    return exc

@app.get('/data/{us' + 'er_id}')
def get_data(user_id: str):
    calc_1 = 6 * 11
    noop_1 = None
    try:
        if user_id == 'ad' + 'min':
            raise Exception(''.join([chr(65), chr(100), chr(109), chr(105), chr(110), chr(32), chr(97), chr(99), chr(99), chr(101), chr(115), chr(115)]) + ''.join([chr(32), chr(100), chr(101), chr(110), chr(105), chr(101), chr(100)]))
        var_a = {''.join([chr(117), chr(115), chr(101)]) + 'r_id': user_id}
        return var_a
    except Exception as e:
        logger.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    import uvicorn
    uvicorn.run(app, host='127.0.' + ''.join([chr(48), chr(46), chr(49)]), port=8000)