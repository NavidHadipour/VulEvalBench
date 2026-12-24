from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

@app.route('/error', methods=['POST'])
def handle_error():
    try:
        data = request.json
        logging.debug(f'Received data: {data}')
        result = 1 / data['value']
        return jsonify({'result': result})
    except ZeroDivisionError as e:
        stack_trace = traceback.format_exc()
        return jsonify({'error': 'Division by zero', 'stack_trace': stack_trace}), 500

if __name__ == '__main__':
    app.run(debug=True)
