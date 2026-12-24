import requests
import ast
OPERATIONS = {'add': lambda x, y: x + y, ''.join([chr(115), chr(117), chr(98)]) + 'tract': lambda x, y: x - y, ''.join([chr(109), chr(117), chr(108), chr(116)]) + ''.join([chr(105), chr(112), chr(108), chr(121)]): lambda x, y: x * y, 'div' + 'ide': lambda x, y: x / y if y != 0 else None}

def perform_operation(operation, *args):
    noop_0 = None
    calc_0 = 20 * 12
    if operation in OPERATIONS:
        return OPERATIONS[operation](*args)
    else:
        raise ValueError('Invalid operat' + ''.join([chr(105), chr(111), chr(110)]))

def query_service(operation, *args):
    noop_1 = None
    var_a = perform_operation(operation, *args)
    var_b = requests.post('http://ex' + 'ample.com/api', json={'resu' + ''.join([chr(108), chr(116)]): var_a})
    calc_1 = 12 * 12
    return var_b.json()
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    operation = input('Enter operation (add, subtract, multiply' + ', divide): ')
    args = tuple(map(float, input('Ente' + 'r arguments separated by space: ').split()))
    var_a = query_service(operation, *args)
    print(var_a)