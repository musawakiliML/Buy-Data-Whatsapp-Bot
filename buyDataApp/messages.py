# Messages Templates and functions

# bot_responses = {
#     'menu_1':f"{opening}! {profile_name}, \nWelcome Jauro Data Bot. \nI Can Help you with the following:\n[1] Buy DATA \n[2] Buy Airtime \n[3] Chat With An Agent \n\nTo get Started, Reply with either 1 or 2 based on your preference.\n\nYou can close this session by replying this with 'Q' or 'Quit'",
#     'menu_2':f"Select the Networks:\n[1] AIRTEL \n[2] MTN \n[3] GLO \n[4] 9MOBILE \n\nReply with a number of the network. 1, 2 or 3.",
#     "menu_3": f"Select the Data Type You want to buy:\n[1] SME \n[2] CORPORATE GIFTING \n[3] GIFTING \n\n Reply with a number."
# }
from emoji import emojize

def bot_opening_response(opening: str, profile_name: str):
    bot_reply = f"{opening}! {profile_name} Nice to Meet You., \nI'm Jauro Data Bot {emojize(':robot:', language='alias')}. I Can Help you with the following:\n{emojize(':one:', language='alias')} Buy DATA \n{emojize(':two:', language='alias')} Buy Airtime \n{emojize(':three:', language='alias')} Chat With An Agent \n\nTo get Started, Reply with either 1, 2 or 3 based on your preference.\n\nYou can close this session by replying this with 'Q' or 'Quit'"
    
    return bot_reply


def menu_1():
    '''
    [1] Buy DATA Menu
    '''
    bot_reply = f"Select the Networks:\n{emojize(':one:', language='alias')} AIRTEL \n{emojize(':two:', language='alias')} MTN \n{emojize(':three:', language='alias')} GLO \n{emojize(':four:', language='alias')} 9MOBILE \n Reply with number of the network. 1,2 or 3."
    
    return bot_reply

def menu_2():
    '''
    [2] Buy Airtime Menu
    '''
    pass

def menu_3():
    '''
    [3] Chat With An Agent
    '''
    pass

def menu_4(input):
    '''
    [1] AIRTEL
    [2] MTN
    [3] GLO
    [4] 9MOBILE
        Data Menu
    '''
    if input == "1":
        bot_reply = f"Select the Data Type You want to buy:\n {emojize(':one:', language='alias')} CORPORATE GIFTING"
    elif input == "2":
       bot_reply = f"Select the Data Type You want to buy:\n {emojize(':one:', language='alias')} SME \n {emojize(':two:', language='alias')} CORPORATE GIFTING"
    elif input == "3":
        bot_reply = f"Select the Data Type You want to buy:\n {emojize(':one:', language='alias')} CORPORATE GIFTING"
    elif input == "4":
        bot_reply = f"Select the Data Type You want to buy:\n {emojize(':one:', language='alias')} SME"
    return bot_reply

def menu_5_airtel_cg():
    bot_reply = f"Please select the Data amount you wish to buy.\n{emojize(':one:', language='alias')} 100.0 MB ₦70 30 days validity\n{emojize(':two:', language='alias')} 300.0 MB ₦150 30 days validity\n{emojize(':three:', language='alias')} 500.0 MB ₦180 30 days validity\n{emojize(':four:', language='alias')} 1.0 GB ₦300 30 days validity\n{emojize(':five:', language='alias')} 2.0 GB ₦600 30 days validity\n{emojize(':six:', language='alias')} 5.0 GB ₦1400 30 days validity\n{emojize(':seven:', language='alias')} 10.0 GB ₦2800 30 days validity\n{emojize(':eight:', language='alias')} 15.0 GB ₦3950 30 days validity\n{emojize(':nine:', language='alias')} 20.0 GB ₦5300 30 days validity\nPlease reply with either 1,2,3,4,5 or 6\naccording to the amount you wish to buy."
    
    return bot_reply

def menu_mtn_sme():
    bot_reply = f"Please select the Data amount you wish to buy.\n{emojize(':one:', language='alias')} 500.0 MB ₦150 30 days validity\n{emojize(':two:', language='alias')} 1.0 GB ₦280 30 days validity\n{emojize(':three:', language='alias')} 2.0 GB ₦550 30 days validity\n{emojize(':four:', language='alias')} 3.0 GB ₦820 30 days validity\n{emojize(':five:', language='alias')} 5.0 GB ₦1300 30 days validity\n{emojize(':six:', language='alias')} 10.0 GB ₦2500 30 days validity\nPlease reply with either 1,2,3,4,5 or 6\naccording to the amount you wish to buy."
    
    return bot_reply

def menu_mtn_cg():
    bot_reply = f"Please select the Data amount you wish to buy.\n{emojize(':one:', language='alias')} 500.0 MB ₦150 30 days validity\n{emojize(':two:', language='alias')} 1.0 GB ₦280 30 days validity\n{emojize(':three:', language='alias')} 2.0 GB ₦570 30 days validity\n{emojize(':four:', language='alias')} 3.0 GB ₦840 30 days validity\n{emojize(':five:', language='alias')} 5.0 GB ₦1350 30 days validity\n{emojize(':six:', language='alias')} 10.0 GB ₦2500 30 days validity\n{emojize(':seven:', language='alias')} 15.0 GB ₦3750 30 days validity\n{emojize(':eight:', language='alias')} 20.0 GB ₦5000 30 days validity\n{emojize(':nine:', language='alias')} 40.0 GB ₦10000 30 days validity\nPlease reply with either 1,2,3,4,5 or 6\naccording to the amount you wish to buy."
    
    return bot_reply

def menu_glo_cg():
    
    bot_reply = f"Please select the Data amount you wish to buy.\n{emojize(':one:', language='alias')} 500.0 MB ₦170 30 days validity\n{emojize(':two:', language='alias')} 1.0 GB ₦300 30 days validity\n{emojize(':three:', language='alias')} 2.0 GB ₦600 30 days validity\n{emojize(':four:', language='alias')} 3.0 GB ₦850 30 days validity\n{emojize(':five:', language='alias')} 5.0 GB ₦1400 30 days validity\n{emojize(':six:', language='alias')} 10.0 GB ₦2750 30 days validity\nPlease reply with either 1,2,3,4,5 or 6\naccording to the amount you wish to buy."
    
    return bot_reply

def menu_9mobile_sme():

    bot_reply = f"Please select the Data amount you wish to buy.\n{emojize(':one:', language='alias')} 1.6 GB ₦650 30 days validity\n{emojize(':two:', language='alias')} 2.3 GB ₦850 30 days validity\n{emojize(':three:', language='alias')} 3.3 GB ₦1250 30 days validity\n{emojize(':four:', language='alias')} 4.7 GB ₦1700 30 days validity\n{emojize(':five:', language='alias')} 4.5 GB ₦1800 30 days validity\n{emojize(':six:', language='alias')} 5.0 GB ₦2200 30 days validity\n{emojize(':seven:', language='alias')} 10.0 GB ₦3400 30 days validity\nPlease reply with either 1,2,3,4,5 or 6\naccording to the amount you wish to buy."
    
    return bot_reply

def menu_6():
    bot_reply = f"Please reply with the mobile number you wish to buy for.\n eg. 08012345678"
    return bot_reply

def menu_7():
    bot_reply = f"Please choose payment mode\n{emojize(':one:', language='alias')} Bank account transfer\n{emojize(':two:', language='alias')} MTN airtime transfer\nPlease reply with either 1 or 2 according\nto the payment mode of your preference."
    return bot_reply

def menu_8(network, amount, phone_number, payment_mode):
    bot_reply = f"You wish to buy [{network}] [{amount}] data to [{phone_number}]. You choose [{payment_mode}] as\nyour preferred payment mode.\nReply with Yes to confirm or No to cancel request."
    return bot_reply

def menu_9(amount):
    bot_reply = f"Please send [{amount}] to:\nAccount number: 20002333456\nAccount name: John Doe\nBank name: Kuda Bank\nYour request would be processed automatically once we recieved your payment."
    return bot_reply

def menu_quit():
    bot_reply = "Thank You For the using the Bot, See you next time. Just type 'Hey' To start a conversation."
    return bot_reply

def menu_15() -> None:
    pass

def menu_16():
    pass

def menu_17():
    pass

def menu_18():
    pass