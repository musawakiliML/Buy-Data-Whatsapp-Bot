from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponse
import json
import random

from .models import *
from .functions import *
from .messages import *
from .wallet_funcs import *
from .data_funcs import *
# Create your views here.


def home(request):
    session = UserSessionData.objects.all()
    session.delete()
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
                        if text in quit_bot:
                            check_session = UserSessionData.objects.all()
                            message = menu_quit
                            sendWhatsAppMessage(from_id, message)
                            if check_session:
                                check_session.delete()
                            
                            
                        if text in opening:
                            # Initialize Database and start a session  
                            user_session = UserSessionData(session_id = from_id, username = profile_name, entry_message = text)
                            user_session.save()
                            message = bot_opening_response(opening_msg, profile_name)
                            #session['menu_1'] = message
                            # print(message)
                            sendWhatsAppMessage(from_id, message)
                            # print(check)
                        if text:
                            # Get User Session
                            session = UserSessionData.objects.get(session_id = from_id)
                            if "1" in text and not session.last_input:
                                session.user_input_1 = text
                                session.save()
                                message = menu_1()
                                
                                sendWhatsAppMessage(from_id, message)
                                
                                session.last_input = text
                                session.last_menu = message
                                session.save()
                                
                            elif "1" in text and session.last_input == "1" and "Networks" in session.last_menu:
                                session.user_input_2 = text
                                session.save()
                                message = menu_4(text)
                                
                                sendWhatsAppMessage(from_id, message)
                                
                                session.networks = "Airtel"
                                session.last_input = text
                                session.last_menu = message
                                session.save()
                            
                            elif "1" in text and session.last_input == "1" and "Data Type" in session.last_menu:
                                session.user_input_3 = text
                                session.save()
                                message = menu_5_airtel_cg()
                                
                                sendWhatsAppMessage(from_id, message)
                                
                                session.last_input = text
                                session.last_menu = message
                                session.save()
                            
                            elif "2" in text and session.last_input == "1" and "Networks" in session.last_menu:
                                session.user_input_2 = text
                                session.save()
                                message = menu_4(text)
                                
                                sendWhatsAppMessage(from_id, message)
                                
                                session.networks = "MTN"
                                session.last_input = text
                                session.last_menu = message
                                session.save()
                            
                            elif "1" in text and session.last_input == "2" and "Data Type" in session.last_menu:
                                session.user_input_3 = text
                                session.save()
                                message = menu_mtn_sme()
                                
                                sendWhatsAppMessage(from_id, message)
                                
                                session.last_input = text
                                session.last_menu = message
                                session.save()
                            elif "2" in text and session.last_input == "2" and "Data Type" in session.last_menu:
                                session.user_input_3 = text
                                session.save()
                                message = menu_mtn_cg()
                                
                                sendWhatsAppMessage(from_id, message)
                                
                                session.last_input = text
                                session.last_menu = message
                                session.save()
                            
                            elif "3" in text and session.last_input == "1" and "Networks" in session.last_menu:
                                session.user_input_2 = text
                                session.save()
                                message = menu_4(text)
                                
                                sendWhatsAppMessage(from_id, message)
                                
                                session.networks = "GLO"
                                session.last_input = text
                                session.last_menu = message
                                session.save()
                            
                            elif "1" in text and session.last_input == "3" and "Data Type" in session.last_menu:
                                session.user_input_3 = text
                                session.save()
                                message = menu_glo_cg()
                                
                                sendWhatsAppMessage(from_id, message)
                                
                                session.last_input = text
                                session.last_menu = message
                                session.save()
                            
                            elif "4" in text and session.last_input == "1" and "Networks" in session.last_menu:
                                session.user_input_2 = text
                                session.save()
                                message = menu_4(text)
                                
                                sendWhatsAppMessage(from_id, message)
                                
                                session.networks = "9MOBILE"
                                session.last_input = text
                                session.last_menu = message
                                session.save()
                            
                            elif "1" in text and session.last_input == "4" and "Data Type" in session.last_menu:
                                session.user_input_3 = text
                                session.save()
                                message = menu_9mobile_sme()
                                
                                sendWhatsAppMessage(from_id, message)
                                
                                session.last_input = text
                                session.last_menu = message
                                session.save()    
                            
                            
                            
                            elif "1" in text and session.last_input == "1" and "Data amount" in session.last_menu:
                                session.user_input_4 = text
                                session.save()
                                message = menu_6()
                                
                                sendWhatsAppMessage(from_id, message)
                                
                                session.amount = "200"
                                session.last_input = text
                                session.last_menu = message
                                session.save()
                            elif session.last_input == "1" and "mobile number" in session.last_menu:
                                session.user_input_number = text
                                session.save()
                                
                                if not session.user_input_number.isdigit():
                                    message = "Please input a mobile number:"
                                    sendWhatsAppMessage(from_id, message)
                                elif len(session.user_input_number) < 11:
                                    #print("hey")
                                    message = "Please input a mobile number with 11 digits"
                                    sendWhatsAppMessage(from_id, message)
                                else:
                                    message = menu_7()
                                    sendWhatsAppMessage(from_id, message)
                
                                    session.last_input = text
                                    session.last_menu = message
                                    session.save()
                                    
                            elif session.user_input_number and "choose payment mode" in session.last_menu:
                                session.user_input_5 = text
                                session.save()
                                if text == "1":
                                    session.payment_mode = "Bank account transfer"
                                else:
                                    session.payment_mode = "MTN airtime transfer"
                                    
                                message = menu_8(session.networks, session.amount, session.user_input_number, session.payment_mode)
                                sendWhatsAppMessage(from_id, message)
                                    
                                session.last_input = text
                                session.last_menu = message
                                session.save()
                            
                            elif session.user_input_5 == "1" and "preferred payment mode" in session.last_menu:
                                session.user_input_6 = text
                                session.save()
                                
                                # Initialize Transaction
                                transactionReference = init_transaction(session.amount)
                                
                                # Get Bank Transfer Details
                                bankTransferDetails = init_bank_transfer(transactionReference)
                                message = f"Please send [{session.amount}] to:\nAccount number:{bankTransferDetails['Account Number']}\nAccount name:{bankTransferDetails['Account Name']}\nBank name:{bankTransferDetails['Bank Name']}\nYour request would be processed automatically once we recieved your payment."
                                #message =  menu_9(session.amount)
                                
                                sendWhatsAppMessage(from_id, message)
                                
                                session.last_input = text 
                                session.last_menu = message
                                session.save()
                                
                                while True:
                                    transaction_status = check_transaction_status(transactionReference)
                                    #print(transaction_status['message'])
                                    
                                    if transaction_status['message'] == "Successfull":
                                        payment_message = verify_payment(from_id)
                                        order_message = verify_send_order(session.user_input_2, session.amount, session.user_input_number)
                                        
                                        if session.user_input_2 == "1":
                                            network_id = 4
                                        elif session.user_input_2 == "2":
                                            network_id = 1
                                        elif session.user_input_2 == "3":
                                            network_id = 2
                                        elif session.user_input_2 == "4":
                                            network_id = 3
                                        
                                        
                                        if session.user_input_3 == "1":
                                            if session.user_input_4 == "1":
                                                plan_id = 215
                                                
                                        sendWhatsAppMessage(from_id, payment_message)
                                                
                                        # buy_data_response = buy_data(1, session.user_input_number, 6)
                                        buy_data_response = buy_data(1, session.user_input_number, 6)
                                        
                                        print(buy_data_response)
                                        
                                        if "error" in buy_data_response.keys():
                                            message = f"Error Pls send a message to us @ 09012345678. To Solve your issue."
                                            sendWhatsAppMessage(from_id, message)
                                        elif buy_data_response["Status"] == "successful":
                                    
                                            sendWhatsAppMessage(from_id, order_message)
                                        elif buy_data_response['Status'] == "failed":
                                            message = f"Error Pls send a message to us @ 09012345678. To Solve your issue."
                                            sendWhatsAppMessage(from_id, message)
                                        
                                        session.delete()     
                                        break
                                    else:
                                        continue     
                                
                            #elif session.last_input == "yes" and "Account number" in session.last_menu:     
                except:
                    pass

        return HttpResponse("Success", status=200)
