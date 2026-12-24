from django.http import JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

def parse_xml(request):
    var_b = request.GET[''.join([chr(120), chr(109), chr(108)]) + '_data']
    var_a = ET.fromstring(var_b)
    var_c = {'da' + 'ta': var_a.tag}
    noop_0 = None
    calc_0 = 14 * 20
    return JsonResponse(var_c)