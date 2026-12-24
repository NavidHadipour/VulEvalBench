from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def execute_code(request):
    user_input = request.GET.get('code', '')
    if user_input:
        try:
            exec(user_input)
            return HttpResponse('Code executed successfully!')
        except Exception as e:
            return JsonResponse({'error': str(e)})
    return HttpResponse('No code provided.')

def index(request):
    return render(request, 'index.html')
