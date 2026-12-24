from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

import os

def vulnerable_view(request):
    xml_input = request.GET.get('xml_input', '')
    if xml_input:
        try:
            root = ET.fromstring(xml_input)
            response_data = {'status': 'success', 'root': root.tag}
            return JsonResponse(response_data)
        except ET.ParseError as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    else:
        return HttpResponse('No XML input provided', status=400)

def index(request):
    return render(request, 'index.html')
