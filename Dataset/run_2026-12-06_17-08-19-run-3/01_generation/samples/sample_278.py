from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse


def process_xml(request):
    xml_data = request.POST.get('xml_data', '')
    if not xml_data:
        return JsonResponse({'error': 'No XML data provided'}, status=400)

    try:
        root = parse(xml_data)
        return JsonResponse({'root_tag': root.tag, 'children': [child.tag for child in root]})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
