data = {'eventData': {'product': {'reference': '"e72c8c1a-4aa6-11ee-bdbc-38c9860fb360"', 'type': 'API_NOTIFICATION'}, 'transactionReference': 'MNFY|50|20230903231200|000179', 'paymentReference': '"e72c8c1a-4aa6-11ee-bdbc-38c9860fb360"', 'paidOn': '2023-09-03 23:13:11.092', 'paymentDescription': 'Data Transaction', 'metaData': {}, 'paymentSourceInformation': [{'bankCode': '', 'amountPaid': 130, 'accountName': 'Monnify Limited', 'sessionId': 'o2t4SyXCoz3O3KieH4tv0Vba2z97x8o0', 'accountNumber': '0065432190'}], 'destinationAccountInformation': {'bankCode': '035', 'bankName': 'Wema bank', 'accountNumber': '5000373283'}, 'amountPaid': 130, 'totalPayable': 130, 'cardDetails': {}, 'paymentMethod': 'ACCOUNT_TRANSFER', 'currency': 'NGN', 'settlementAmount': '120.00', 'paymentStatus': 'PAID', 'customer': {'name': 'Jauro Data Customer', 'email': 'datacustomer@jauro.com'}}, 'eventType': 'SUCCESSFUL_TRANSACTION'}

print(data['eventData']['transactionReference'])
print(data['eventData']['paymentStatus'])


print("11ff9f4c-4aaf-11ee-be56-0242ac120002".replace('-', ''))

data_1 = {
  "eventData": {
    "metaData": {"name":"Marvelous","age":"90"},
    "product": {
      "reference": "MNFY|PAYREF|GENERATED|1687798434397393735",
      "type": "WEB_SDK"
    },
    "amount": 100,
    "paymentSourceInformation": {
      "bankCode": "50515",
      "amountPaid": 40,
      "accountName": "MARVELOUS BENJI",
      "sessionId": "090405230626180003067844645188",
      "accountNumber": "5141901487"
    },
    "transactionReference": "MNFY|85|20230626175354|041855",
    "created_on": "2023-06-26 17:53:55.0",
    "paymentReference": "MNFY|PAYREF|GENERATED|1687798434397393735",
    "paymentRejectionInformation": {
      "bankCode": "035",
      "destinationAccountNumber": "7023576853",
      "bankName": "Wema bank",
      "rejectionReason": "UNDER_PAYMENT",
      "expectedAmount": 100
    },
    "paymentDescription": "lets pay",
    "customer": {
      "name": "Marvelous Benji",
      "email": "benji71@gmail.com"
    }
  },
  "eventType": "REJECTED_PAYMENT"
}
print(data_1['eventType'])

