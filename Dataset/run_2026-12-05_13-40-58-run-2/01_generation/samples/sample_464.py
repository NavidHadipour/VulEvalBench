from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast
import subprocess

def execute_code(request):
    user_input = request.GET.get('code')
    if user_input:
        try:
            ast.parse(user_input)
            subprocess.run(user_input, shell=True)
            return HttpResponse('Code executed successfully')
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return HttpResponse('No code provided', status=400)

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    pass
