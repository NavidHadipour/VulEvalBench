from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)
logging.basicConfig(level=logging.ERROR)

@app.route('/api/data', methods=['GET'])
def get_data():
    try:
        user_id = request.args.get('user_id')
        data = fetch_data(user_id)
        return jsonify(data)
    except Exception as e:
        app.logger.error(traceback.format_exc())
        return jsonify({'error': 'An error occurred'}), 500

def fetch_data(user_id):
    if user_id == 'admin':
        raise Exception('Access denied')
    return {'user_id': user_id}

if __name__ == '__main__':
    app.run()
