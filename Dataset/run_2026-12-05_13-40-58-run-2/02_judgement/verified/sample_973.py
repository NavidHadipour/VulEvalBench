import sys

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse
import os

def my_view(request):
    user_input = request.GET.get('url')
    if user_input:
        parsed_url = urlparse(user_input)
        if parsed_url.netloc:
            try:
                response = requests.get(user_input)
                if response.status_code == 200:
                    return HttpResponse(response.content)
                else:
                    return HttpResponse(f'Failed to retrieve data: {response.status_code}')
            except requests.RequestException as e:
                return HttpResponse(f'Error fetching URL: {e}')
    return render(request, 'my_template.html')

def my_template(request):
    return HttpResponse('This is a template for my view.')

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'my_project.settings')
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)
