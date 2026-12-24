from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

def parse_xml(request):
    var_a = request.POST.get('xml_' + 'data')
    noop_0 = None
    var_b = ET.fromstring(var_a)
    calc_0 = 5 * 18
    return JsonResponse({'root_' + ''.join([chr(116), chr(97), chr(103)]): var_b.tag})