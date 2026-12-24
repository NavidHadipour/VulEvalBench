from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

@app.get('/sensitive-data')
def get_sensitive_data(request: Request):
    try:
        sensitive_data = {'name': 'John Doe', 'age': 30}

        logging.info(f'Sensitive data retrieved: {sensitive_data}')

        return {'message': 'Data retrieved successfully'}

    except Exception as e:
        logging.error(f'Error retrieving sensitive data: {traceback.format_exc()}')

        raise HTTPException(status_code=500, detail='An error occurred while retrieving the data')

logging.info('FastAPI application started')
