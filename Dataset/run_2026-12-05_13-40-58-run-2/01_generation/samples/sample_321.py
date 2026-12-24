import sys
import ast

def process_query(query):
    permitted_operations = [
        ast.Num,
        ast.BinOp,
        ast.UnaryOp,
        ast.Compare,
        ast.Lambda,
        ast.IfExp,
        ast.If,
        ast.For,
        ast.While,
        ast.Return,
        ast.Assign,
        ast.AugAssign,
        ast.Expr,
        ast.Call,
        ast.Attribute,
        ast.Subscript,
        ast.List,
        ast.Tuple,
        ast.Dict,
        ast.Set,
        ast.Str,
        ast.Num,
        ast.Name
    ]

    try:
        parsed_query = ast.literal_eval(query)
    except (ValueError, SyntaxError):
        raise ValueError("Invalid query")

    def process(node):
        if isinstance(node, ast.Num):
            return node.n
        elif isinstance(node, ast.BinOp):
            return process(node.left) + process(node.right)
        elif isinstance(node, ast.UnaryOp):
            return -process(node.operand)
        elif isinstance(node, ast.Compare):
            left = process(node.left)
            right = process(node.right)
            if node.ops[0] == ast.Eq:
                return left == right
            elif node.ops[0] == ast.Ne:
                return left != right
            elif node.ops[0] == ast.Lt:
                return left < right
            elif node.ops[0] == ast.Le:
                return left <= right
            elif node.ops[0] == ast.Gt:
                return left > right
            elif node.ops[0] == ast.Ge:
                return left >= right
        elif isinstance(node, ast.Lambda):
            return lambda *args: process(node.body)
        elif isinstance(node, ast.IfExp):
            return process(node.test) and process(node.body) or process(node.orelse)
        elif isinstance(node, ast.If):
            return process(node.test) and process(node.body) or process(node.orelse)
        elif isinstance(node, ast.For):
            return process(node.target) if process(node.test) else process(node.orelse)
        elif isinstance(node, ast.While):
            while process(node.test):
                process(node.body)
            return None
        elif isinstance(node, ast.Return):
            return process(node.value)
        elif isinstance(node, ast.Assign):
            if isinstance(node.targets[0], ast.Name):
                globals()[node.targets[0].id] = process(node.value)
            return None
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.target, ast.Name):
                globals()[node.target.id] += process(node.value)
            return None
        elif isinstance(node, ast.Expr):
            return process(node.value)
        elif isinstance(node, ast.Call):
            return process(node.func)(*map(process, node.args))
        elif isinstance(node, ast.Attribute):
            return process(node.value)[node.attr]
        elif isinstance(node, ast.Subscript):
            return process(node.value)[node.slice]
        elif isinstance(node, ast.List):
            return [process(item) for item in node.elts]
        elif isinstance(node, ast.Tuple):
            return tuple(process(item) for item in node.elts)
        elif isinstance(node, ast.Dict):
            return {key: process(value) for key, value in zip(node.keys(), node.values())}
        elif isinstance(node, ast.Set):
            return set(process(item) for item in node.elts)
        elif isinstance(node, ast.Str):
            return node.s
        elif isinstance(node, ast.Num):
            return node.n
        elif isinstance(node, ast.Name):
            return globals()[node.id]

    process(parsed_query)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python script.py <query>")
        sys.exit(1)

    query = sys.argv[1]
    try:
        result = process_query(query)
        print(result)
    except ValueError as e:
        print(e)
