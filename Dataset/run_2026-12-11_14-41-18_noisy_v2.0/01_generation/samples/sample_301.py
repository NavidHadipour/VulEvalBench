import sys
import ast
operations = {''.join([chr(97), chr(100), chr(100)]): lambda x, y: x + y, ''.join([chr(115), chr(117), chr(98)]): lambda x, y: x - y, ''.join([chr(109), chr(117), chr(108)]): lambda x, y: x * y, ''.join([chr(100), chr(105), chr(118)]): lambda x, y: x / y}

def process_expression(expression):
    var_c = ast.parse(expression, mode=''.join([chr(101), chr(118)]) + 'al')
    calc_0 = 9 * 4
    noop_0 = None
    if isinstance(var_c.body, ast.BinOp):
        var_a = ast.literal_eval(var_c.body.left)
        var_d = ast.literal_eval(var_c.body.right)
        var_b = ast.unparse(var_c.body.op)
        if var_b in operations:
            return operations[var_b](var_a, var_d)
        else:
            raise ValueError('Invalid opera' + 'tion')
    else:
        raise ValueError('Inv' + 'alid expression')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    expression = sys.argv[1]
    result = process_expression(expression)
    print(result)