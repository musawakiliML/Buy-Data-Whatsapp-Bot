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

    #print(response.text)
    r_dict = json.loads(response.text)
    
    return r_dict

# def buy_data(network_id, phone_number, plan_id):
    
#     error = {"error":["SME Data not available on this network currently"]}
    
#     success = {"id":430375,"network":4,"ident":"18202773216698b14a","balance_before":"5018.5999999999985","balance_after":"4853.5999999999985","mobile_number":"09124169689","plan":215,"Status":"successful","plan_network":"AIRTEL","plan_name":"500.0MB","plan_amount":"165.0","create_date":"2023-03-03T21:21:53.029270+01:00","Ported_number":True}
    
#     return success


# if "error" in error.keys():
#     pass
# if success['Status'] == "successful":
#     print("Great")


# test = buy_data(1,"09124169689", 6)
# if test['Status'] == "failed":
#     print(test)
# elif "error" in test.keys():
#     print("error")
# if test['Status'] == "successful":
#     print("successfull")