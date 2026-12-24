from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def search(request):
    query = request.GET.get('q', '')
    subprocess.call(['grep', query, '/etc/passwd'])
    return HttpResponse('Search complete')

if __name__ == '__main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application()
