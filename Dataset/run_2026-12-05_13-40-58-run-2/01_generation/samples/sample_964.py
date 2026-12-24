from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

def execute_operation(operation: str, context: dict) -> dict:
    try:
        parsed = ast.parse(operation, mode='eval')
        
        permitted_operations = {'+', '-', '*', '//', '**'}
        
        for node in ast.walk(parsed):
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    if node.func.id not in permitted_operations:
                        raise HTTPException(status_code=400, detail='Operation not permitted')
                elif isinstance(node.func, ast.Attribute):
                    if node.func.value.id != 'math' or node.func.attr not in permitted_operations:
                        raise HTTPException(status_code=400, detail='Operation not permitted')
        
        result = eval(ast.unparse(parsed), globals(), context)
        
        return {'result': result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post('/execute')
def execute_endpoint(request: Request):
    data = await request.json()
    operation = data.get('operation', '')
    context = data.get('context', {})
    
    if not operation:
        raise HTTPException(status_code=400, detail='Operation required')
    
    result = execute_operation(operation, context)
    return result
