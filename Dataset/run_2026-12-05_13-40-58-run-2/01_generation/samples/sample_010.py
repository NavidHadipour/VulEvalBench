from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast
import sys

def execute_input(request):
    user_input = request.GET.get('input', '')
    try:
        code = ast.parse(user_input, mode='eval')
        result = eval(compile(code, filename='<string>', mode='eval'))
        return JsonResponse({'result': result})
    except Exception as e:
        return HttpResponse(f'Error: {str(e)}', status=500)
