from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

def safe_eval(code):
    allowed_ops = {
        'add': lambda x, y: x + y,
        'sub': lambda x, y: x - y,
        'mul': lambda x, y: x * y,
        'div': lambda x, y: x / y,
        'pow': lambda x, y: x ** y,
        'mod': lambda x, y: x % y,
    }

    try:
        parsed = ast.parse(code, mode='eval')
        if isinstance(parsed, ast.Expression):
            node = parsed.body
            if isinstance(node, ast.Num):
                return node.n
            elif isinstance(node, ast.BinOp):
                left = safe_eval(ast.unparse(node.left))
                right = safe_eval(ast.unparse(node.right))
                return allowed_ops[ast.unparse(node.op)](left, right)
            else:
                raise ValueError('Unsupported expression type')
        else:
            raise ValueError('Unsupported code type')
    except (SyntaxError, ValueError) as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post('/calculate')
async def calculate(request: Request):
    expression = await request.json()
    result = safe_eval(expression)

    return {'result': result}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
