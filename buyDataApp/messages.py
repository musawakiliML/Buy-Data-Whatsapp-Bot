# Messages Templates and functions

# bot_responses = {
#     'menu_1':f"{opening}! {profile_name}, \nWelcome Jauro Data Bot. \nI Can Help you with the following:\n[1] Buy DATA \n[2] Buy Airtime \n[3] Chat With An Agent \n\nTo get Started, Reply with either 1 or 2 based on your preference.\n\nYou can close this session by replying this with 'Q' or 'Quit'",
#     'menu_2':f"Select the Networks:\n[1] AIRTEL \n[2] MTN \n[3] GLO \n[4] 9MOBILE \n\nReply with a number of the network. 1, 2 or 3.",
#     "menu_3": f"Select the Data Type You want to buy:\n[1] SME \n[2] CORPORATE GIFTING \n[3] GIFTING \n\n Reply with a number."
# }




def bot_opening_response(opening: str, profile_name: str):
    bot_reply = f"{opening}! {profile_name}, \nWelcome Jauro Data Bot. \nI Can Help you with the following:\n[1] Buy DATA \n[2] Buy Airtime \n[3] Chat With An Agent \n\nTo get Started, Reply with either 1, 2 or 3 based on your preference.\n\nYou can close this session by replying this with 'Q' or 'Quit'"
    
    return bot_reply


def menu_1():
    '''
    [1] Buy DATA Menu
    '''
    bot_reply = f"Select the Networks:\n[1] AIRTEL \n[2] MTN \n[3] GLO \n[4] 9MOBILE \n Reply with number of the network. 1,2 or 3."
    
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

def menu_4():
    '''
    [1] AIRTEL
    [2] MTN
    [3] GLO
    [4] 9MOBILE
        Data Menu
    '''
    bot_reply = f"Select the Data Type You want to buy:\n[1] SME \n[2] CORPORATE GIFTING \n[3] GIFTING"
    return bot_reply

def menu_5():
    '''
    '''
    
    bot_reply = f"Please select the Data amount you wish to buy.\n[1] 500MB N200 30 days validity\n[2] 1GB N300 30 days validity\n[3] 2GB N600 30 days validity\n[4] 3GB N900 30 days validity\n[5] 5GB N1,500 30 days validity\n[6] 10GB N3,000 30 days validity\nPlease reply with either 1,2,3,4,5 or 6\naccording to the amount you wish to buy."
    
    return bot_reply

def menu_6():
    bot_reply = f"Please reply with the mobile number you wish to buy for.\n eg. 08012345678"
    return bot_reply

def menu_7():
    bot_reply = f"Please choose payment mode\n[1] Bank account transfer\n[2] MTN airtime transfer\nPlease reply with either 1 or 2 according\nto the payment mode of your preference."
    return bot_reply

def menu_8(network, amount, phone_number, payment_mode):
    bot_reply = f"You wish to buy [{network}] [{amount}] data to [{phone_number}]. You choose [{payment_mode}] as\nyour preferred payment mode.\nReply with Yes to confirm or No to cancel request."
    return bot_reply

def menu_9(amount):
    bot_reply = f"Please send [{amount}] to:\nAccount number: 20002333456\nAccount name: John Doe\nBank name: Kuda Bank\nYour request would be processed automatically once we recieved your payment."
    return bot_reply

def menu_10():
    pass

def menu_11():
    pass

def menu_12():
    pass

def menu_13():
    pass

def menu_14():
    pass

def menu_15():
    pass

def menu_16():
    pass

def menu_17():
    pass

def menu_18():
    pass