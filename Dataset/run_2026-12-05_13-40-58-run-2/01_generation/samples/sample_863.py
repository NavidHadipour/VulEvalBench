from fastapi import FastAPI, Request, HTTPException
import ast
from ast import literal_eval

app = FastAPI()

def process_input(input_data):
    try:
        data = literal_eval(input_data)
        return data
    except (ValueError, SyntaxError):
        raise HTTPException(status_code=400, detail='Invalid input')

@app.post('/process')
def process_endpoint(request: Request):
    input_data = (await request.body()).decode('utf-8')
    result = process_input(input_data)
    return result

if __name__ == '__main__':
    app.run(debug=True)
