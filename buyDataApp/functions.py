from django.conf import settings
import requests
import uuid
from .models import UserSessionData
# settings.configure()
from .wallet_funcs import *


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
