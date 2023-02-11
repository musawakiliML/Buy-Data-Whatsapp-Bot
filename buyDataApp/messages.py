# Messages Templates and functions

# bot_responses = {
#     'menu_1':f"{opening}! {profile_name}, \nWelcome Jauro Data Bot. \nI Can Help you with the following:\n[1] Buy DATA \n[2] Buy Airtime \n[3] Chat With An Agent \n\nTo get Started, Reply with either 1 or 2 based on your preference.\n\nYou can close this session by replying this with 'Q' or 'Quit'",
#     'menu_2':f"Select the Networks:\n[1] AIRTEL \n[2] MTN \n[3] GLO \n[4] 9MOBILE \n\nReply with a number of the network. 1, 2 or 3.",
#     "menu_3": f"Select the Data Type You want to buy:\n[1] SME \n[2] CORPORATE GIFTING \n[3] GIFTING \n\n Reply with a number."
# }




def bot_opening_response(opening, profile_name):
    bot_reply = f"{opening}! {profile_name}, \nWelcome Jauro Data Bot. \nI Can Help you with the following:\n[1] Buy DATA \n[2] Buy Airtime \n[3] Chat With An Agent \n\nTo get Started, Reply with either 1 or 2 based on your preference.\n\nYou can close this session by replying this with 'Q' or 'Quit'"
    
    return bot_reply


def buy_data_responses():
    pass