from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast
import subprocess

def my_view(request):
    if request.method == 'POST':
        user_input = request.POST.get('input')
        try:
            result = ast.literal_eval(user_input)
        except (ValueError, SyntaxError):
            return JsonResponse({'error': 'Invalid input'}), 400
        return HttpResponse(result)

    return render(request, 'my_template.html')
