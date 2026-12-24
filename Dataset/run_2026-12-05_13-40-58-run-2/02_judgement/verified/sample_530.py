from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

def safe_view(request):
    if request.method == 'POST':
        xml_data = request.body.decode('utf-8')
        root = ET.fromstring(xml_data)
        return HttpResponse('XML parsed successfully')
    else:
        return render(request, 'index.html')
