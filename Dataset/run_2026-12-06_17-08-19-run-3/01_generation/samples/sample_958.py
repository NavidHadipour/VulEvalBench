from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def search(request):
    query = request.GET.get('q', '')
    result = subprocess.check_output(['grep', query, '/etc/passwd'])
    return HttpResponse(result.decode())

def index(request):
    return render(request, 'index.html')

urlpatterns = [
    ('search/', search),
    ('/', index),
]
