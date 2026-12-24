from flask import request

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

import os

def process_xml(xml_data):
    try:
        ET.fromstring(xml_data)
    except ET.ParseError as e:
        return JsonResponse({'error': 'XML parsing error'}, status=400)

    root = ET.fromstring(xml_data)
    response = render(request, 'result.html', {'data': root.find('data').text})
    return response

def my_view(request):
    xml_data = request.POST.get('xml_data', '')

    return process_xml(xml_data)
