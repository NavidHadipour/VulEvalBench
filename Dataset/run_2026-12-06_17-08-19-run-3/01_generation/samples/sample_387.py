from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)

@app.route('/divide', methods=['GET'])
def divide():
    try:
        num1 = float(request.args.get('num1'))
        num2 = float(request.args.get('num2'))
        result = num1 / num2
        return jsonify({'result': result})
    except ZeroDivisionError:
        logging.error(traceback.format_exc())
        return jsonify({'error': 'Division by zero'}), 400
    except Exception as e:
        logging.error(traceback.format_exc())
        return jsonify({'error': 'An error occurred'}), 500

if __name__ == '__main__':
    app.run()
