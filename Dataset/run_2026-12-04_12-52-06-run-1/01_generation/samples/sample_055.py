from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl
import os

def my_view(request):
    url = 'https://example.com/api/data'
    try:
        response = requests.get(url, verify=True)
        response.raise_for_status()
        return JsonResponse(response.json())
    except requests.exceptions.HTTPError as http_err:
        return HttpResponse(f'HTTP error occurred: {http_err}', status=500)
    except requests.exceptions.ConnectionError as conn_err:
        return HttpResponse(f'Connection error occurred: {conn_err}', status=500)
    except requests.exceptions.Timeout as timeout_err:
        return HttpResponse(f'Timeout error occurred: {timeout_err}', status=500)
    except requests.exceptions.RequestException as req_err:
        return HttpResponse(f'Request error occurred: {req_err}', status=500)
    except Exception as err:
        return HttpResponse(f'An unexpected error occurred: {err}', status=500)
