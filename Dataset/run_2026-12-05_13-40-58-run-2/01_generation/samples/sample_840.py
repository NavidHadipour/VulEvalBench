from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

from django.conf import settings

SECRET_KEY = settings.SECRET_KEY

def execute_code(code):
    try:
        ast.parse(code)
        return HttpResponse('Code is valid')
    except SyntaxError:
        return HttpResponse('Code is invalid')


def execute_request(request):
    code = request.GET.get('code', '')
    if code:
        return execute_code(code)
    else:
        return HttpResponse('No code provided')


def view(request):
    return render(request, 'index.html')
