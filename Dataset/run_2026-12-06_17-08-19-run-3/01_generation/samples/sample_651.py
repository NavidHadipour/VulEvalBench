from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

@app.get('/data')
async def get_data(request: Request):
    try:
        raise ValueError('Something went wrong')
    except Exception as e:
        logging.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
