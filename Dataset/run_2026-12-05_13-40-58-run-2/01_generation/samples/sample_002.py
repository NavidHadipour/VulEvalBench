from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

def handle_request(request: Request):
    query_param = request.query_params.get('q')

    try:
        result = process_data(query_param)

        return {'message': 'Data processed successfully'}

    except Exception as e:
        logging.error('Error processing data: %s', traceback.format_exc())

        return {'message': 'An error occurred while processing the data'}

def process_data(data):
    if data is None or data == 'invalid':
        raise ValueError('Invalid data provided')

    return f'Data processed: {data}'

@app.get('/process')
def process_endpoint(request: Request):
    return handle_request(request)

if __name__ == '__main__':
    logging.basicConfig(level=logging.ERROR)
    app.run(debug=False)
