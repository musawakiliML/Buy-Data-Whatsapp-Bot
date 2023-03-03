import requests
import json


def buy_data(network_id, phone_number, plan_id):
    
    url = "https://jaurodata.com/api/data/"
    
    payload_data = {
        "network":network_id,
        "mobile_number": phone_number,
        "plan": plan_id,
        "Ported_number":True
    }

    payload = json.dumps(payload_data)
    # print(payload)
    
    headers = {
    'Authorization': 'Token 2ba81b935e227fccae6ed9ceed3e779a3b199cd5',
    'Content-Type': 'application/json'
    }

    response = requests.request("POST", url, headers=headers, data=payload)

    print(response.text)
 

buy_data(1,"09095263835", 6)

