from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

@app.route('/info', methods=['GET'])
def get_info():
    try:
        data = request.args.get('data')
        if data == 'secret':
            raise ValueError('Access denied')
        return jsonify({'data': data})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run()
