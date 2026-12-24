from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

@app.get('/error')
def handle_error(request: Request):
    try:
        raise Exception('Sensitive information leaked')
    except Exception as e:
        logging.error(traceback.format_exc())
        return {'error': 'An error occurred'}
