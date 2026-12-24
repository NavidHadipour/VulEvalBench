from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

import os

def vulnerable_view(request):
    file_path = os.path.join(os.path.dirname(__file__), 'untrusted_data.xml')
    tree = ET.parse(file_path)
    root = tree.getroot()

    for element in root:
        print(element.tag, element.text)

    return HttpResponse('Data processed successfully')
