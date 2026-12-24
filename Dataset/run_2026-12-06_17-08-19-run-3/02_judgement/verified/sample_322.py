from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

logging.basicConfig(filename='app.log', level=logging.ERROR)

@app.route('/api/data', methods=['GET'])
def get_data():
    try:
        user_id = request.args.get('id')
        data = fetch_data_from_db(user_id)
        return jsonify(data)
    except Exception as e:
        logging.error(traceback.format_exc())
        return jsonify({'error': 'An error occurred'}), 500

def fetch_data_from_db(user_id):
    if user_id == 'admin':
        raise Exception('Access denied')
    return {'id': user_id, 'name': 'Example User'}

if __name__ == '__main__':
    app.run()
