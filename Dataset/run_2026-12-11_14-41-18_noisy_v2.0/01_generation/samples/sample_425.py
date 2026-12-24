from django.http import JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

def process_xml(request):
    calc_0 = 3 * 7
    var_b = request.POST.get(''.join([chr(120), chr(109), chr(108), chr(95)]) + 'data')
    var_c = ET.fromstring(var_b)
    noop_0 = None
    var_a = {''.join([chr(116), chr(97), chr(103)]): var_c.tag, ''.join([chr(116), chr(101)]) + ''.join([chr(120), chr(116)]): var_c.text}
    return JsonResponse(var_a)

def index(request):
    calc_1 = 7 * 15
    noop_1 = None
    return render(request, 'index.h' + ''.join([chr(116), chr(109), chr(108)]))
if __name__ == '__mai' + 'n__':
    from django.conf import settings
    settings.configure(DEBUG=True, ROOT_URLCONF=__name__)
    from django.core.management import execute_from_command_line
    execute_from_command_line()