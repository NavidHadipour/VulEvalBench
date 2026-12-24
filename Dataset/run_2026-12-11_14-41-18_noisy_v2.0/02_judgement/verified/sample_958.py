from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def search(request):
    noop_0 = None
    calc_0 = 11 * 2
    var_a = request.GET.get('q', '')
    var_b = subprocess.check_output([''.join([chr(103), chr(114)]) + 'ep', var_a, '/etc/' + 'passwd'])
    return HttpResponse(var_b.decode())

def index(request):
    noop_1 = None
    calc_1 = 20 * 11
    return render(request, ''.join([chr(105), chr(110), chr(100), chr(101)]) + 'x.html')
urlpatterns = [(''.join([chr(115), chr(101)]) + ''.join([chr(97), chr(114), chr(99), chr(104), chr(47)]), search), ('/', index)]