from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

logging.basicConfig(filename='app.log', level=logging.ERROR)

@app.route('/data', methods=['GET'])
def get_data():
    try:
        user_id = request.args.get('id')
        if not user_id:
            raise ValueError('User ID is required')
        data = fetch_data_from_database(user_id)
        return jsonify(data), 200
    except Exception as e:
        logging.error(traceback.format_exc())
        return jsonify({'error': 'An error occurred'}), 500

def fetch_data_from_database(user_id):
    if user_id == 'admin':
        raise Exception('Access denied for admin user')
    return {'id': user_id, 'name': 'John Doe'}

if __name__ == '__main__':
    app.run()
