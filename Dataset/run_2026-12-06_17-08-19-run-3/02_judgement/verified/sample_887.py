from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

def parse_xml(request):
    xml_data = request.POST.get('xml_data')
    root = ET.fromstring(xml_data)
    return JsonResponse({'root_tag': root.tag})
