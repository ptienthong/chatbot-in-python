import json
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from .chatbot_service import bot

# Terminal UI view
def terminal(request):
    return render(request, 'chatapp/terminal.html')

@csrf_exempt  # for quick dev; prefer CSRF tokens in production
@require_POST
def get_bot_response(request):
    try:
        payload = json.loads(request.body)
        user_text = payload.get('message', '').strip()
        if not user_text:
            return HttpResponseBadRequest("No message provided")

        # Get response from ChatterBot
        bot_response = bot.get_response(user_text)
        return JsonResponse({
            'message': str(bot_response)
        })
    except json.JSONDecodeError:
        return HttpResponseBadRequest("Invalid JSON")
