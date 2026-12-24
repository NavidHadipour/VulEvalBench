from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

def process_xml(request):
    xml_data = request.POST.get('xml_data', '')
    try:
        root = parse(ET.fromstring(xml_data))
        return JsonResponse({'status': 'success', 'data': root.tag})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)})
