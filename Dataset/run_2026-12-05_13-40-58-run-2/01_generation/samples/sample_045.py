from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def insecure_view(request):
    user_input = request.GET.get('input')
    if user_input:
        try:
            result = ast.literal_eval(user_input)
            return HttpResponse(f'Eval result: {result}')
        except (ValueError, SyntaxError):
            return HttpResponse('Invalid input', status=400)
    return HttpResponse('No input provided', status=400)
