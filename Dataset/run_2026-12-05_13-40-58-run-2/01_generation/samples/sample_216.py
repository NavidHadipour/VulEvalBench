from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def my_view(request):
    user_input = request.GET.get('user_input', '')
    safe_input = html.escape(user_input)
    response = render(request, 'my_template.html', {'safe_input': safe_input})
    return response
