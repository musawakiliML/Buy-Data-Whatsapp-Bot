from django.conf import settings
from django.contrib.auth.models import User
import requests
import uuid
import random
from .models import UserSessionData, UserProfile, DataBundle
# settings.configure()
from .wallet_funcs import *
from .messages import *


def sendWhatsAppMessage(phone_number, message):
    headers = {"Authorization": settings.WHATSAPP_TOKEN}
    payload = {
        "messaging_product": "whatsapp",
        "reciepient_type": "individual",
        "to": phone_number,
        "type": "text",
        "text": {
            "body": message
        }
    }
    response = requests.post(settings.WHATSAPP_URL,
                             headers=headers, json=payload)
    ans = response.json()
    return ans


def verify_payment(user):
    order_id = uuid.uuid1()
    user_session = UserSessionData.objects.get(session_id=user)
    user_session.order_id = order_id
    user_session.save()

    message = f"We've recieved your payment and your order has been dispatched successfully. Your order reference number is [{order_id}]."

    return message

def verify_send_order(network_id: str, amount: str, number: str):
    if network_id == "1":
        message = f"N{amount} data has been delivered successfully to {number}\n Dial *140# to check data balance."
    elif network_id == "2":
        message = f"N{amount} data has been delivered successfully to {number}\n Dial *461*4# to check SME data balance or *131*4# or *460*260# to check Gifting data balance."
    elif network_id == "3":
        message = f"N{amount} data has been delivered successfully to {number}\n Dial *127*0# to check data balance."
    elif network_id == "4":
        message = f"N{amount} data has been delivered successfully to {number}\n Dial *228# to check data balance."
    
    return message


def handle_whatsapp_chat(phonenumber, text, profilename, phoneid):
    # Check if chat session exists
    try:
        chat = UserSessionData.objects.get.all(user_profile__phone_number=phonenumber)
    except:
        if User.objects.filter(username=phoneid).exists():
            user = User.objects.get(username=phoneid)
            user_profile = user.userprofile
        else:
            # create a user
            user = User.objects.create_user(
                username=phoneid,
                email="chat@jaurodata.com",
                password="password",
                first_name=profilename,)
            
            # create profile
            user_profile = UserProfile.objects.create(
                user=user,
                phone_number=phonenumber,
                phone_id=phoneid,)
        
        # create chat session
        chat = UserSessionData.objects.create(user_profile=user_profile)

        # Welcome Message
        opening = ['hi', 'Hi', 'Hello', 'Hello', 'Hey', 'hey']
        quit_bot = ['q', 'Q', 'Quit', 'quit', 'QUIT']
        opening_msg = random.choice(opening).upper()

        if text in opening:
            message = bot_opening_response(opening_msg, profilename)
            sendWhatsAppMessage(phonenumber, message)
            
    if chat.user_input_1:
        if chat.user_input_2:
            pass
            # if chat.user_input_3:
            #     pass
            # else:
            #    try:
            #        check_type = int(text.replace(' ', ''))
            #        if check_type == 1:
            #           pass 
            #    except:
            #        pass 
        else:
            try:
                check_type =int(text.replace(' ', ''))
                if check_type == 1:
                    chat.user_input_2 = text
                    chat.save()
                    message = menu_4(str(1))
                    sendWhatsAppMessage(phonenumber, message)
                elif check_type == 2:
                    chat.user_input_2 = text
                    chat.save()
                    message = menu_4(str(2))
                    sendWhatsAppMessage(phonenumber, message)
                elif check_type == 3:
                    chat.user_input_2 = text
                    chat.save()
                    message = menu_4(str(3))
                    sendWhatsAppMessage(phonenumber, message)
                elif check_type == 4:
                    chat.user_input_2 = text
                    chat.save()
                    message = menu_4(str(4))
                    sendWhatsAppMessage(phonenumber, message)
                else:
                    message = "Try Again! Please Enter a Number:"
                    sendWhatsAppMessage(phonenumber, message)
            except:
                message = "Please Enter a Number:"
                sendWhatsAppMessage(phonenumber, message)
    else:
        try:
            check_type = int(text.replace(' ',''))
            if check_type == 1:
                chat.user_input_1 = text
                chat.save()
                message = menu_1()
                sendWhatsAppMessage(phonenumber, message)
            else:
                message = "Try Again! Please Enter a Number:"
                sendWhatsAppMessage(phonenumber, message)
        except:
            message = "Try Again! Please Enter a Number:"
            sendWhatsAppMessage(phonenumber, message)
        

















# phone_number = "2348102778677"
# message = "hello this is a test message!!!"

# sendWhatsAppMessage(phone_number, message)

# Token - jauro


# if '1' in text and 'Buy DATA' in session['menu_1']: #and previous_state == '1':
#                             message = f"Select the Networks:\n[1] AIRTEL \n[2] MTN \n[3] GLO \n[4] 9MOBILE \n\nReply with a number of the network. 1, 2 or 3."
#                             sendWhatsAppMessage(from_id, message)
#                             session['menu_2'] = message
#                             previous_state = '2'
#                         if '1' in text and 'AIRTEL' in session['menu_2']:
#                             message = f"Select the Data Type You want to buy:\n[1] SME \n[2] CORPORATE GIFTING \n[3] GIFTING \n\n Reply with a number."
#                             sendWhatsAppMessage(from_id, message)
#                             session['menu_3'] = message

#                         print(session)
#                         # if


#                         # message = f"RE: {text} was recieved.."
#                         # print(text)
#                         # ans = sendWhatsAppMessage(from_id, message)
#                         print(ans)
