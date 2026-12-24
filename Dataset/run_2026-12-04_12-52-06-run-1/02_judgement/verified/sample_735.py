from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

from typing import Any

def process_request(request: Any) -> HttpResponse:
    serialized_data = request.GET.get('data', '')

    try:
        data = pickle.loads(serialized_data)
        processed_data = process_data(data)

        return JsonResponse({'processed_data': processed_data})

    except (pickle.UnpicklingError, EOFError) as e:
        return HttpResponse('Deserialization error: ' + str(e), status=400)


def process_data(data: Any) -> Any:
    return data
