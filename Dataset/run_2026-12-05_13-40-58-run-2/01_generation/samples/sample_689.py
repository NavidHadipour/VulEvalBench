from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

def handle_request(request: Request):
    try:
        data = await request.json()
        query = data.get('query')
        if query:
            logging.info(f'Query received: {query}')
        else:
            raise HTTPException(status_code=400, detail='Query parameter is required')
        result = query.upper()
        return {'result': result}
    except Exception as e:
        logging.error(f'An error occurred: {str(e)}', exc_info=True)
        return {'error': 'An error occurred while processing your request. Please try again later.'}

def main():
    app = FastAPI()
    app.add_api_route('/process', handle_request, methods=['POST'])
    logging.basicConfig(level=logging.INFO)
    app.run(debug=False)

if __name__ == '__main__':
    main()
