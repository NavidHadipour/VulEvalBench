from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def vulnerable_view(request):
    user_input = request.GET.get('user_input')
    if user_input:
        try:
            result = eval(user_input)
            return JsonResponse({'result': result})
        except Exception as e:
            return HttpResponse(f'Error: {e}', status=500)
    else:
        return JsonResponse({'error': 'No input provided'}),
