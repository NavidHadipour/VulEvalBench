from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

logger = logging.getLogger(__name__)
logger.setLevel(logging.ERROR)

@app.post('/query')
def process_query(request: Request):
    try:
        query = request.json()
        result = process_data(query)
        return {'status': 'success', 'data': result}

    except Exception as e:
        logger.error(traceback.format_exc())
        return {'status': 'error', 'message': 'An error occurred while processing your query.'}


def process_data(query):
    if query.get('sensitive_info'):
        raise ValueError('Sensitive information detected in query.')
    return {'processed': True}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
