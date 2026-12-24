from flask import request

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

import os

user_input = request.POST.get('user_input', '')

try:
    result = ast.literal_eval(user_input)
except (ValueError, SyntaxError):
    result = 'Invalid input'

if isinstance(result, list):
    processed_result = [x * 2 for x in result]
else:
    processed_result = result

return JsonResponse(processed_result)
