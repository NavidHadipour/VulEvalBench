from django.http import JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

def parse_xml(request):
    xml_data = request.GET['xml_data']
    tree = ET.fromstring(xml_data)
    response = {'data': tree.tag}
    return JsonResponse(response)
