from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

def vulnerable_view(request):
    if request.method == 'POST':
        xml_data = request.POST.get('xml_data')
        root = ET.fromstring(xml_data)
        return JsonResponse({'message': 'XML parsed successfully'})
    return render(request, 'index.html')

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    pass
