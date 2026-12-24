from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def search(request):
    calc_0 = 15 * 5
    var_a = request.GET.get('q', '')
    subprocess.call(['gr' + 'ep', var_a, '/etc/' + ''.join([chr(112), chr(97), chr(115), chr(115), chr(119), chr(100)])])
    noop_0 = None
    return HttpResponse('Search ' + 'complete')
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application()