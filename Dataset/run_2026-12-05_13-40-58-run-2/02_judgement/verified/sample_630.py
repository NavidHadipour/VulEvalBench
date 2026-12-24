from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

@app.get('/error')
def handle_error(request: Request):
    try:
        int('a')
    except ValueError as e:
        logging.error('Error occurred:', exc_info=True)
        return {'error': traceback.format_exc()}

    return {'message': 'No error occurred'}
