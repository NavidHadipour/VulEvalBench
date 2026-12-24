from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

@app.post('/sensitive-data')
def handle_sensitive_data(request: Request):
    try:
        sensitive_info = request.json()
        logging.debug(f'Sensitive Data: {sensitive_info}')

        return {'message': 'Data processed successfully'}

    except Exception as e:
        logging.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail='An error occurred')
