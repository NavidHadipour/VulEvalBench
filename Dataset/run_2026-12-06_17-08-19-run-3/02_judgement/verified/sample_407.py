from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)
logger = logging.getLogger(__name__)
logger.setLevel(logging.ERROR)

@app.route('/parse', methods=['GET'])
def parse_value():
    value = request.args.get('value')
    try:
        result = int(value)
    except ValueError:
        logger.error(f'Invalid value: {value}', exc_info=True)
        return jsonify({'error': 'Invalid input'}), 400

    if result < 0:
        logger.error(f'Negative value: {result}', exc_info=True)
        return jsonify({'error': 'Negative value not allowed'}), 400

    return jsonify({'result': result})

if __name__ == '__main__':
    app.run()
