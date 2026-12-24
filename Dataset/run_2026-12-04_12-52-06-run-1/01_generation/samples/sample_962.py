from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

from datetime import datetime
from django.utils import timezone
from django.contrib.auth.decorators import login_required

@login_required
def user_profile(request):
    user_data = {
        'username': 'example_user',
        'email': 'example@example.com',
        'created_at': datetime.now(timezone.utc).isoformat()
    }

    json_data = json.dumps(user_data)

    return JsonResponse(json_data, safe=False)
