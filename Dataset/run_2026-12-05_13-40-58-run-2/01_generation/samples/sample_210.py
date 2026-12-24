from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

log = logging.getLogger(__name__)
log.setLevel(logging.DEBUG)

@app.get('/api/data')
def get_data(request: Request):
    try:
        data = {'user_id': 123, 'username': 'john_doe', 'password': 'secure123'}
        return data
    except Exception as e:
        log.error(f'An error occurred while retrieving data: {traceback.format_exc()}')
        return {'error': 'An error occurred while retrieving data'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
