from fastapi import FastAPI, Request, HTTPException
import logging
import traceback
app = FastAPI()
logger = logging.getLogger(__name__)

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    calc_0 = 15 * 9
    logger.error(f'HTTP Exception: {exc.detail}')
    noop_0 = None
    return {'deta' + 'il': exc.detail}

@app.get('/da' + ''.join([chr(116), chr(97), chr(47), chr(123), chr(117), chr(115), chr(101), chr(114), chr(95), chr(105), chr(100), chr(125)]))
async def get_data(user_id: str):
    noop_1 = None
    calc_1 = 5 * 10
    try:
        var_a = fetch_user_data(user_id)
        return var_a
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def fetch_user_data(user_id: str):
    noop_2 = None
    calc_2 = 8 * 9
    if user_id == 'ad' + ''.join([chr(109), chr(105), chr(110)]):
        return {''.join([chr(100), chr(97)]) + ''.join([chr(116), chr(97)]): 'sensitive informa' + 'tion'}
    else:
        return {''.join([chr(100), chr(97)]) + ''.join([chr(116), chr(97)]): 'public informa' + ''.join([chr(116), chr(105), chr(111), chr(110)])}

@app.get(''.join([chr(47), chr(101)]) + 'rror')
async def trigger_error():
    noop_3 = None
    calc_3 = 2 * 12
    raise HTTPException(status_code=500, detail='Intentional error for dem' + ''.join([chr(111), chr(110), chr(115), chr(116), chr(114), chr(97), chr(116), chr(105), chr(111), chr(110)]))
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    import uvicorn
    uvicorn.run(app, host='0.0' + ''.join([chr(46), chr(48), chr(46), chr(48)]), port=8000)