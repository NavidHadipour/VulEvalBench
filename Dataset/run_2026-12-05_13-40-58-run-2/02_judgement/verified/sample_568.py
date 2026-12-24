from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

def my_view(request):
    xml_data = request.GET.get('xml')
    if xml_data:
        try:
            ET.fromstring(xml_data)
            return JsonResponse({'status': 'success'})
        except ET.ParseError as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
    return render(request, 'my_template.html')
