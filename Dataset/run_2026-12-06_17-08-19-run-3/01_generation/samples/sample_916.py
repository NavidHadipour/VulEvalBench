from django.http import JsonResponse

from django.http import HttpResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

def process_xml(request):
    xml_data = request.POST.get('xml_data')
    if not xml_data:
        return JsonResponse({'error': 'No XML data provided'}, status=400)

    try:
        tree = parse(ET.fromstring(xml_data), forbid_dtd=True, forbid_entities=True)
        return JsonResponse({'message': 'XML processed successfully'}, status=200)
    except ET.ParseError as e:
        return JsonResponse({'error': str(e)}, status=400)
