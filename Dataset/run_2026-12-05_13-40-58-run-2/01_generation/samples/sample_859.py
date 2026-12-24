from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

def sensitive_info(request: Request) -> dict:
    try:
        data = request.json()
        if data['sensitive_key'] == 'bad_value':
            raise ValueError('Sensitive data accessed without permission')
        return {'status': 'success', 'data': data}
    except Exception as e:
        logging.error(traceback.format_exc())
        return {'status': 'error', 'error': traceback.format_exc()}

@app.get('/api/data')
def read_data(request: Request) -> dict:
    return sensitive_info(request)
