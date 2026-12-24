from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def execute_code(request):
    user_input = request.POST.get('code')
    try:
        code = ast.literal_eval(user_input)
    except ValueError:
        return HttpResponse('Invalid input', status=400)

    try:
        result = exec(code)
        return JsonResponse({'result': 'Code executed successfully'})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
