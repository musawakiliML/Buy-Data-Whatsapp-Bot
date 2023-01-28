from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponse
import json

from .functions import *
# Create your views here.


def home(request):
    context = {

    }
    return render(request, 'index.html', context)


@csrf_exempt
def whatsAppWebhook(request):
    if request.method == "GET":
        VERIFY_TOKEN = "jauro"
        mode = request.GET["hub.mode"]
        token = request.GET['hub.verify_token']
        challenge = request.GET['hub.challenge']

        if mode == 'subscribe' and token == VERIFY_TOKEN:
            return HttpResponse(challenge, status=200)
        else:
            return HttpResponse("Forbidden", status=403)

    if request.method == "POST":
        data = json.loads(request.body)
        # print(data)
        if ('object' in data) and ('entry' in data):
            # print(data['object'])
            if data['object'] == 'whatsapp_business_account':
                # print(data['entry'])
                try:
                    for entry in data['entry']:
                        # print(entry)
                        phone_number = entry['changes'][0]['value']['metadata']['display_phone_number']
                        phone_id = entry['changes'][0]['value']['metadata']['phone_number_id']
                        profile_name = entry['changes'][0]['value']['contacts'][0]['profile']['name']
                        whatsapp_id = entry['changes'][0]['value']['contacts'][0]['wa_id']
                        from_id = entry['changes'][0]['value']['messages'][0]['from']
                        message_id = entry['changes'][0]['value']['messages'][0]['id']
                        timestamp = entry['changes'][0]['value']['messages'][0]['timestamp']
                        text = entry['changes'][0]['value']['messages'][0]['text']['body']

                        phone_number_to = "2348102778677"
                        message = f"RE: {text} was recieved.."
                        print(text)
                        ans = sendWhatsAppMessage(phone_number_to, message)
                        print(ans)
                except:
                    pass

        return HttpResponse("Success", status=200)
