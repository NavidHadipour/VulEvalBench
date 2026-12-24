from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

import os

def vulnerable_view(request):
    user_input = request.GET.get('input', '')

    xml_data = f"<root>{user_input}</root>"

    try:
        root = ET.fromstring(xml_data)
        processed_data = root.text

        return JsonResponse({'result': processed_data})
    except ET.ParseError as e:
        return HttpResponse(f"Error parsing XML: {e}", status=400)

from django.urls import path
urlpatterns = [
    path('vulnerable/', vulnerable_view, name='vulnerable_view'),
]
