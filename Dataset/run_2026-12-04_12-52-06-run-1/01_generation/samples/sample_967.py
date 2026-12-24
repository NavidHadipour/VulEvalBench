from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def view_with_credentials(request):
    api_key = os.getenv('API_KEY', 'default_api_key')

    response = make_query(api_key)

    return JsonResponse(response)


def make_query(api_key):
    return {'status': 'success', 'data': 'Query result' if api_key == 'default_api_key' else 'Access denied'}


def another_view(request):
    return render(request, 'another_template.html')
