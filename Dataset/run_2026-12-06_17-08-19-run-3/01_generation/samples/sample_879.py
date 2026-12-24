from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)
logging.basicConfig(filename='app.log', level=logging.ERROR)

@app.route('/api/data', methods=['GET'])
def get_data():
    try:
        user_id = request.args.get('user_id')
        data = get_user_data(user_id)
        return jsonify(data)
    except Exception as e:
        app.logger.error(traceback.format_exc())
        return jsonify({'error': 'An error occurred'}), 500

def get_user_data(user_id):
    if not user_id:
        raise ValueError('User ID is required')
    if user_id == 'admin':
        raise Exception('Access denied')
    return {'user_id': user_id, 'data': 'some data'}

if __name__ == '__main__':
    app.run()
