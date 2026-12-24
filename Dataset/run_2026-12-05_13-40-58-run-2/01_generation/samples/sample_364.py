from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def dangerous_view(request):
    user_input = request.GET.get('command')
    if user_input:
        try:
            result = ast.literal_eval(user_input)
            return JsonResponse({'result': result})
        except (ValueError, SyntaxError):
            return HttpResponse('Invalid input', status=400)
    return render(request, 'index.html')
