from flask import request

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def safe_view(request):
    user_input = request.GET.get('user_input', '')
    try:
        ast.literal_eval(user_input)
        return HttpResponse('Valid input')
    except (ValueError, SyntaxError):
        return HttpResponse('Invalid input')

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    import sys
    sys.exit(render(request, 'index.html'))
