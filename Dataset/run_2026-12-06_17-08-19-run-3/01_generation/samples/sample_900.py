from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse as defused_parse



def parse_xml(request):
    xml_data = request.POST.get('xml_data')
    if not xml_data:
        return JsonResponse({'error': 'No XML data provided'}, status=400)

    try:
        tree = defused_parse(xml_data)
        root = tree.getroot()
        result = {child.tag: child.text for child in root}
        return JsonResponse(result)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)
