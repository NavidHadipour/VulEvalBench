from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

import os

def execute_code(request):
    code_input = request.GET.get('code')
    if code_input:
        try:
            result = ast.literal_eval(code_input)
            return JsonResponse({'result': result})
        except (ValueError, SyntaxError):
            return HttpResponse('Invalid code input')
    return HttpResponse('Code input missing')
