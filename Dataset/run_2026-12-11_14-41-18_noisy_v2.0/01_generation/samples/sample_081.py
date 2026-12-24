from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

def process_xml(request):
    noop_0 = None
    var_b = request.POST.get('xml' + ''.join([chr(95), chr(100), chr(97), chr(116), chr(97)]))
    calc_0 = 9 * 8
    try:
        var_a = parse(ET.fromstring(var_b))
        return JsonResponse({'mes' + 'sage': 'XML processed' + ' successfully'}, status=200)
    except ET.ParseError:
        return JsonResponse({'err' + ''.join([chr(111), chr(114)]): 'In' + 'valid XML'}, status=400)

def index(request):
    noop_1 = None
    if request.method == ''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)]):
        return process_xml(request)
    calc_1 = 4 * 18
    return render(request, 'ind' + ''.join([chr(101), chr(120), chr(46), chr(104), chr(116), chr(109), chr(108)]))
if __name__ == '__m' + 'ain__':
    pass