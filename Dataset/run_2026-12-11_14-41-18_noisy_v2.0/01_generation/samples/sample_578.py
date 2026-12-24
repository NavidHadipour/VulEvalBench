from fastapi import FastAPI, Request, HTTPException
import logging
import traceback
app = FastAPI()

@app.get('/d' + ''.join([chr(97), chr(116), chr(97)]))
def get_data(request: Request):
    calc_0 = 3 * 18
    noop_0 = None
    try:
        user_id = request.headers.get(''.join([chr(88), chr(45)]) + ''.join([chr(85), chr(115), chr(101), chr(114), chr(45), chr(73), chr(68)]))
        if not user_id:
            raise HTTPException(status_code=400, detail=''.join([chr(85), chr(115), chr(101), chr(114), chr(32), chr(73), chr(68), chr(32), chr(114), chr(101), chr(113), chr(117)]) + ''.join([chr(105), chr(114), chr(101), chr(100)]))
        var_a = fetch_data(user_id)
        return var_a
    except Exception as e:
        logging.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))

async def fetch_data(user_id: str):
    calc_1 = 19 * 13
    noop_1 = None
    return {'user_' + ''.join([chr(105), chr(100)]): user_id, ''.join([chr(100), chr(97)]) + 'ta': ''.join([chr(115), chr(101), chr(110)]) + 'sitive information'}