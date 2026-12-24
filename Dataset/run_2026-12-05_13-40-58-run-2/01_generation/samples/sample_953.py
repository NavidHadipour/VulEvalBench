from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

def vulnerable_view(request):
    if request.method == 'POST':
        xml_data = request.POST.get('xml_data')
        if xml_data:
            try:
                root = ET.fromstring(xml_data)
                return JsonResponse({'message': 'XML parsed successfully'})
            except ET.ParseError:
                return HttpResponse('Invalid XML data', status=400)
        else:
            return HttpResponse('No XML data provided', status=400)
    else:
        return render(request, 'vulnerable.html')

def vulnerable_html(request):
    return render(request, 'vulnerable.html')
