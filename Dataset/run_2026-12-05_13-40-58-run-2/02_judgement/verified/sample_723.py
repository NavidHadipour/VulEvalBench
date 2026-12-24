from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html


def my_view(request):
    user_input = request.GET.get('input', '')
    sanitized_input = html.escape(user_input)
    response = render(request, 'my_template.html', {'input': sanitized_input})
    return response


def my_template(request):
    input = request.GET.get('input', '')
    return HttpResponse(f"<h1>User Input: {input}</h1>")
