import math
import os
import random
import re
import sys
import time

from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_code(code_input):
    permitted_operations = {
        'print': print,
        'sum': sum,
        'len': len,
        'max': max,
        'min': min,
        'filter': filter,
        'map': map,
        'list': list,
        'dict': dict,
        'set': set,
        'type': type,
        'isinstance': isinstance,
        'all': all,
        'any': any,
        'sorted': sorted,
        're': re,
        'os': os,
        'sys': sys,
        'math': math,
        'random': random,
        'time': time
    }

    try:
        safe_operations = ast.literal_eval(code_input)

        for operation, args in safe_operations.items():
            if operation in permitted_operations:
                result = permitted_operations[operation](*args)
                return jsonify(result)

        return jsonify({'error': 'Invalid operation'}), 400

    except (ValueError, SyntaxError) as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=False)
