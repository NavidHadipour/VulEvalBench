from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def execute_custom_operation(request):
    if request.method == 'POST':
        custom_code = request.POST.get('code')
        if custom_code:
            try:
                parsed_code = ast.literal_eval(custom_code)
                result = parsed_code()
                return JsonResponse({'result': result})
            except (ValueError, SyntaxError) as e:
                return JsonResponse({'error': str(e)}, status=400)
    return render(request, 'index.html')

def index(request):
    return HttpResponse('Enter code to execute it safely.')

from django.urls import path
from . import views

urlpatterns = [
    path('execute', views.execute_custom_operation, name='execute_custom_operation'),
]
