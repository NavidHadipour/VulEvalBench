from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast
import os

def execute_code(request):
    code = request.GET.get('code', '')
    if not code:
        return HttpResponse('No code provided', status=400)

    try:
        ast.literal_eval(code)

        exec(code)

        return JsonResponse({'status': 'success'})

    except (SyntaxError, ValueError):
        return HttpResponse('Invalid code', status=400)

    except Exception as e:
        return HttpResponse(f'Error executing code: {str(e)}', status=500)

from django.urls import path

tasks = [
    path('execute/', execute_code, name='execute_code'),
]

urlpatterns = tasks
