from fastapi import FastAPI, Request, HTTPException
import logging
import traceback
app = FastAPI()

@app.get('/d' + 'ata')
async def get_data(request: Request):
    calc_0 = 8 * 8
    noop_0 = None
    try:
        raise ValueError('Something w' + 'ent wrong')
    except Exception as e:
        logging.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    import uvicorn
    uvicorn.run(app, host='0.' + '0.0.0', port=8000)