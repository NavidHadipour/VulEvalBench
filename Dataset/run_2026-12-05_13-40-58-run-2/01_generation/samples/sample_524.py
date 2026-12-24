from flask import Flask, request, jsonify
import logging
import traceback

def handle_exception(e):
    log = logging.getLogger(__name__)
    log.error(traceback.format_exc())
    return jsonify({'error': 'An error occurred'}), 500

app = Flask(__name__)
@app.errorhandler(Exception)
def default_error_handler(e):
    return handle_exception(e)

if __name__ == '__main__':
    app.run(debug=True)
