from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponse
import json
import random

from .functions import *
from .messages import *
# Create your views here.

session = {}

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

                        # phone_number_to = "2348102778677"
                        opening = ['hi', 'Hi', 'Hello', 'Hello', 'Hey', 'hey']
                        quit_bot = ['q', 'Q', 'Quit', 'quit', 'QUIT']
                        opening_msg = random.choice(opening).upper()
                        if text in opening:
                            message = bot_opening_response(opening_msg, profile_name)
                            session['menu_1'] = message
                            # print(message)
                            check = sendWhatsAppMessage(from_id, message)
                            # print(check)
                            previous_state = "1"
                        if '1' in text and 'Buy DATA' in session['menu_1']: #and previous_state == '1':
                            message = f"Select the Networks:\n[1] AIRTEL \n[2] MTN \n[3] GLO \n[4] 9MOBILE \n\nReply with a number of the network. 1, 2 or 3."
                            sendWhatsAppMessage(from_id, message)
                            session['menu_2'] = message
                            previous_state = '2'
                        if '1' in text and 'AIRTEL' in session['menu_2']:
                            message = f"Select the Data Type You want to buy:\n[1] SME \n[2] CORPORATE GIFTING \n[3] GIFTING \n\n Reply with a number."
                            sendWhatsAppMessage(from_id, message)
                            session['menu_3'] = message
                        
                        print(session)                        
                        # if 
                            
                            
                        # message = f"RE: {text} was recieved.."
                        # print(text)
                        # ans = sendWhatsAppMessage(from_id, message)
                        # print(ans)
                except:
                    pass

        return HttpResponse("Success", status=200)
