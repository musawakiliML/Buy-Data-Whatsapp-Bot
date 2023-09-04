from django.conf import settings
from django.contrib.auth.models import User
import requests
import uuid
import random
from .models import UserSessionData, UserProfile, DataBundle
# settings.configure()
from .models import *
from .functions import *
from .messages import *
from .wallet_funcs import *
from .data_funcs import *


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

def handle_whatsapp_chat(phonenumber, text, profilename, phoneid):
    # Check if chat session exists
    try:
        chat = UserSessionData.objects.get(user_profile__phone_number=phonenumber)
        # print(chat)
            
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
        chat = UserSessionData.objects.create(
            user_profile=user_profile,
            session_id=phoneid,
            username=profilename,
            phone_number=phonenumber)

        # Welcome Message
        opening = ['hi', 'Hi', 'Hello', 'Hello', 'Hey', 'hey']
        opening_msg = random.choice(opening).upper()

        if text in opening:
            message = bot_opening_response(opening_msg, profilename)
            sendWhatsAppMessage(phonenumber, message)

    quit_bot = ['q', 'Q', 'Quit', 'quit', 'QUIT']
    # Conversation logic
    if chat.entry_message:
        if chat.user_input_1:
            if chat.user_input_2:
                if chat.user_input_3:
                    if chat.user_input_4:
                        if chat.user_input_number:
                            if chat.user_input_5:
                                if chat.user_input_6:
                                    if text in quit_bot:
                                            user = User.objects.get(username=phoneid)
                                            user.delete()
                                            message = menu_quit()
                                            sendWhatsAppMessage(phonenumber, message)
                                else:
                                    try:
                                        check_type = int(text.replace(' ',''))
                                        if check_type == 1:
                                            chat.user_input_6 = text
                                            chat.save()
                                            amount = chat.amount.split("₦")[1]
                                            print(amount)

                                            # Initialize Transaction
                                            transaction_reference = init_transaction(amount)

                                            # Save Transaction reference
                                            chat.transaction_reference = transaction_reference
                                            chat.save()
                                            # print(transaction_reference)

                                            # Get Bank Transfer Details
                                            bank_transfer_details = init_bank_transfer(transaction_reference)
                                            # print(bank_transfer_details)
                                            account_number = bank_transfer_details['Account Number']
                                            account_name = bank_transfer_details['Account Name']
                                            bank_name = bank_transfer_details['Bank Name']
                                            message = menu_9(chat.amount,
                                                             account_name, account_number, bank_name)
                                            sendWhatsAppMessage(phonenumber, message)

                                        elif check_type == 2:
                                            user = User.objects.get(username=phoneid)
                                            user.delete()
                                            message = menu_quit()
                                            sendWhatsAppMessage(phonenumber, message)

                                        else:
                                            message = "Try Again! Please Enter a valid Input:"
                                            sendWhatsAppMessage(phonenumber, message)

                                    except:
                                        if text in quit_bot:
                                            user = User.objects.get(username=phoneid)
                                            user.delete()
                                            message = menu_quit()
                                            sendWhatsAppMessage(phonenumber, message)
                                        else:
                                            message = "Please Enter a valid Input: this"
                                            sendWhatsAppMessage(phonenumber, message)
                            else:
                                try:
                                    check_type = int(text.replace(' ',''))
                                    if check_type == 1:
                                        chat.user_input_5 = text
                                        chat.payment_mode = "Bank Transfer"
                                        chat.save()
                                        message = menu_8(chat.networks, chat.amount, chat.user_input_number, chat.payment_mode, chat.data_bundle)
                                        sendWhatsAppMessage(phonenumber, message)
                                    elif check_type == 2:
                                        chat.user_input_5 = text
                                        chat.save()
                                        message = "Feature Unavailable!!!"
                                        sendWhatsAppMessage(phonenumber, message)
                                    else:
                                        message = "Try Again! Please Enter a valid Input:"
                                        sendWhatsAppMessage(phonenumber, message)
                                except:
                                    if text in quit_bot:
                                        user = User.objects.get(username=phoneid)
                                        user.delete()
                                        message = menu_quit()
                                        sendWhatsAppMessage(phonenumber, message)
                                    else:
                                        message = "Please Enter a valid Input:"
                                        sendWhatsAppMessage(phonenumber, message)
                        else:
                            try:
                                check_type = text.replace(' ', '')
                                if len(check_type) == 11:
                                    chat.user_input_number = text
                                    chat.save()
                                    message = menu_7()
                                    sendWhatsAppMessage(phonenumber, message)
                                else:
                                    message = "Try Again! Please Enter a valid Phone Number:"
                                    sendWhatsAppMessage(phonenumber, message)
                            except:
                                if text in quit_bot:
                                    user = User.objects.get(username=phoneid)
                                    user.delete()
                                    message = menu_quit()
                                    sendWhatsAppMessage(phonenumber, message)
                                else:
                                    message = "Please Enter a valid Phone Number:"
                                    sendWhatsAppMessage(phonenumber, message)
                    else:
                        try:
                            check_type =int(text.replace(' ', ''))

                            # Airtel COG

                            if check_type == 1 and chat.user_input_2 == "1" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "100 MB"
                                chat.amount = "₦70"
                                chat.data_id = "230"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 2 and chat.user_input_2 == "1" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "300 MB"
                                chat.amount = "₦150"
                                chat.data_id = "231"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 3 and chat.user_input_2 == "1" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "500 MB"
                                chat.amount = "₦180"
                                chat.data_id = "215"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 4 and chat.user_input_2 == "1" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "1 GB"
                                chat.amount = "₦300"
                                chat.data_id = "214"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 5 and chat.user_input_2 == "1" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "2 GB"
                                chat.amount = "₦600"
                                chat.data_id = "216"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 6 and chat.user_input_2 == "1" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "5 GB"
                                chat.amount = "₦1400"
                                chat.data_id = "217"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 7 and chat.user_input_2 == "1" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "10 GB"
                                chat.amount = "₦2800"
                                chat.data_id = "229"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 8 and chat.user_input_2 == "1" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "15 GB"
                                chat.amount = "₦3950"
                                chat.data_id = "233"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 9 and chat.user_input_2 == "1" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "20 GB"
                                chat.amount = "₦5300"
                                chat.data_id = "232"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)

                            # MTN SME

                            elif check_type == 1 and chat.user_input_2 == "2" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "500 MB"
                                chat.amount = "₦150"
                                chat.data_id = "6"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 2 and chat.user_input_2 == "2" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "1 GB"
                                chat.amount = "₦280"
                                chat.data_id = "7"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 3 and chat.user_input_2 == "2" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "2 GB"
                                chat.amount = "₦550"
                                chat.data_id = "8"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 4 and chat.user_input_2 == "2" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "3 GB"
                                chat.amount = "₦820"
                                chat.data_id = "44"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 5 and chat.user_input_2 == "2" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "5 GB"
                                chat.amount = "₦1300"
                                chat.data_id = "11"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 6 and chat.user_input_2 == "2" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "10 GB"
                                chat.amount = "₦2500"
                                chat.data_id = "43"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            
                            # MTN COG
    
                            elif check_type == 1 and chat.user_input_2 == "2" and chat.user_input_3 == "2":
                                chat.user_input_4 = text
                                chat.data_bundle = "500 MB"
                                chat.amount = "₦150"
                                chat.data_id = "209"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 2 and chat.user_input_2 == "2" and chat.user_input_3 == "2":
                                chat.user_input_4 = text
                                chat.data_bundle = "1 GB"
                                chat.amount = "₦280"
                                chat.data_id = "207"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 3 and chat.user_input_2 == "2" and chat.user_input_3 == "2":
                                chat.user_input_4 = text
                                chat.data_bundle = "2 GB"
                                chat.amount = "₦570"
                                chat.data_id = "208"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 4 and chat.user_input_2 == "2" and chat.user_input_3 == "2":
                                chat.user_input_4 = text
                                chat.data_bundle = "3 GB"
                                chat.amount = "₦840"
                                chat.data_id = "210"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 5 and chat.user_input_2 == "2" and chat.user_input_3 == "2":
                                chat.user_input_4 = text
                                chat.data_bundle = "5 GB"
                                chat.amount = "₦1350"
                                chat.data_id = "211"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 6 and chat.user_input_2 == "2" and chat.user_input_3 == "2":
                                chat.user_input_4 = text
                                chat.data_bundle = "10 GB"
                                chat.amount = "₦2500"
                                chat.data_id = "212"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 7 and chat.user_input_2 == "2" and chat.user_input_3 == "2":
                                chat.user_input_4 = text
                                chat.data_bundle = "15 GB"
                                chat.amount = "₦3750"
                                chat.data_id = "50"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 8 and chat.user_input_2 == "2" and chat.user_input_3 == "2":
                                chat.user_input_4 = text
                                chat.data_bundle = "20 GB"
                                chat.amount = "₦5000"
                                chat.data_id = "213"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 9 and chat.user_input_2 == "2" and chat.user_input_3 == "2":
                                chat.user_input_4 = text
                                chat.data_bundle = "40 GB"
                                chat.amount = "₦10,000"
                                chat.data_id = "51"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)

                            # GLO COG

                            elif check_type == 1 and chat.user_input_2 == "3" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "500 MB"
                                chat.amount = "₦170"
                                chat.data_id = "234"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 2 and chat.user_input_2 == "3" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "1 GB"
                                chat.amount = "₦300"
                                chat.data_id = "235"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 3 and chat.user_input_2 == "3" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "2 GB"
                                chat.amount = "₦600"
                                chat.data_id = "236"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 4 and chat.user_input_2 == "3" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "3 GB"
                                chat.amount = "₦850"
                                chat.data_id = "237"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 5 and chat.user_input_2 == "3" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "5 GB"
                                chat.amount = "₦1400"
                                chat.data_id = "238"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 6 and chat.user_input_2 == "3" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "10 GB"
                                chat.amount = "₦2750"
                                chat.data_id = "239"
                                chat.save()
                                message = menu_6()
                                sendWhatsAppMessage(phonenumber, message)
                            
                            # 9MOBILE SME

                            elif check_type == 1 and chat.user_input_2 == "4" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "1.6 GB"
                                chat.amount = "₦650"
                                chat.data_id = "222"
                                chat.save()
                                message = menu_9mobile_sme()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 2 and chat.user_input_2 == "4" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "2.3 GB"
                                chat.amount = "₦850"
                                chat.data_id = "223"
                                chat.save()
                                message = menu_9mobile_sme()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 3 and chat.user_input_2 == "4" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "3.3 GB"
                                chat.amount = "₦1250"
                                chat.data_id = "224"
                                chat.save()
                                message = menu_9mobile_sme()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 4 and chat.user_input_2 == "4" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "4.7 GB"
                                chat.amount = "₦1700"
                                chat.data_id = "225"
                                chat.save()
                                message = menu_9mobile_sme()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 5 and chat.user_input_2 == "4" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "4.5 GB"
                                chat.amount = "₦1800"
                                chat.data_id = "226"
                                chat.save()
                                message = menu_9mobile_sme()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 6 and chat.user_input_2 == "4" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "5 GB"
                                chat.amount = "₦2200"
                                chat.data_id = "227"
                                chat.save()
                                message = menu_9mobile_sme()
                                sendWhatsAppMessage(phonenumber, message)
                            elif check_type == 7 and chat.user_input_2 == "4" and chat.user_input_3 == "1":
                                chat.user_input_4 = text
                                chat.data_bundle = "10 GB"
                                chat.amount = "₦3400"
                                chat.data_id = "228"
                                chat.save()
                                message = menu_9mobile_sme()
                                sendWhatsAppMessage(phonenumber, message)
                            
                            else:
                                message = "Try Again! Please Enter a Number:"
                                sendWhatsAppMessage(phonenumber, message)
                        except:
                            if text in quit_bot:
                                user = User.objects.get(username=phoneid)
                                user.delete()
                                message = menu_quit()
                                sendWhatsAppMessage(phonenumber, message)
                            else:
                                message = "Please Enter a Number:"
                                sendWhatsAppMessage(phonenumber, message)
                else:
                    try:
                        check_type =int(text.replace(' ', ''))
                        if check_type == 1 and chat.user_input_2 == "1":
                            chat.user_input_3 = text
                            chat.networks = "AIRTEL-COG"
                            chat.save()
                            message = menu_5_airtel_cg()
                            sendWhatsAppMessage(phonenumber, message)
                        elif check_type == 1 and chat.user_input_2 == "2":
                            chat.user_input_3 = text
                            chat.networks = "MTN-SME"
                            chat.save()
                            message = menu_mtn_sme()
                            sendWhatsAppMessage(phonenumber, message)
                        elif check_type == 2 and chat.user_input_2 == "2":
                            chat.user_input_3 = text
                            chat.networks = "MTN-COG"
                            chat.save()
                            message = menu_mtn_cg()
                            sendWhatsAppMessage(phonenumber, message)
                        elif check_type == 1 and chat.user_input_2 == "3":
                            chat.user_input_3 = text
                            chat.networks = "GLO-COG"
                            chat.save()
                            message = menu_glo_cg()
                            sendWhatsAppMessage(phonenumber, message)
                        elif check_type == 1 and chat.user_input_2 == "4":
                            chat.user_input_3 = text
                            chat.networks = "9MOBILE-SME"
                            chat.save()
                            message = menu_9mobile_sme()
                            sendWhatsAppMessage(phonenumber, message)
                        else:
                            message = "Try Again! Please Enter a Number:"
                            sendWhatsAppMessage(phonenumber, message)
                    except:
                        if text in quit_bot:
                            user = User.objects.get(username=phoneid)
                            user.delete()
                            message = menu_quit()
                            sendWhatsAppMessage(phonenumber, message)
                        else:
                            message = "Please Enter a Number:"
                            sendWhatsAppMessage(phonenumber, message)           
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
                    if text in quit_bot:
                        user = User.objects.get(username=phoneid)
                        user.delete()
                        message = menu_quit()
                        sendWhatsAppMessage(phonenumber, message)
                    else:
                        message = "Please Enter a Number:"
                        sendWhatsAppMessage(phonenumber, message) 
        else:
            try:
                check_type =int(text.replace(' ', ''))
                if check_type == 1:
                    chat.user_input_1 = text
                    chat.save()
                    message = menu_1()
                    sendWhatsAppMessage(phonenumber, message)
                else:
                    message = "Try Again! Please Enter a Number:"
                    sendWhatsAppMessage(phonenumber, message)
            except:
                if text in quit_bot:
                    user = User.objects.get(username=phoneid)
                    user.delete()
                    message = menu_quit()
                    sendWhatsAppMessage(phonenumber, message)
                else:
                    message = "Please Enter a Number:"
                    sendWhatsAppMessage(phonenumber, message)
    else:
        chat.entry_message = text
        chat.save()