data = {'eventData': {'product': {'reference': '"e72c8c1a-4aa6-11ee-bdbc-38c9860fb360"', 'type': 'API_NOTIFICATION'}, 'transactionReference': 'MNFY|50|20230903231200|000179', 'paymentReference': '"e72c8c1a-4aa6-11ee-bdbc-38c9860fb360"', 'paidOn': '2023-09-03 23:13:11.092', 'paymentDescription': 'Data Transaction', 'metaData': {}, 'paymentSourceInformation': [{'bankCode': '', 'amountPaid': 130, 'accountName': 'Monnify Limited', 'sessionId': 'o2t4SyXCoz3O3KieH4tv0Vba2z97x8o0', 'accountNumber': '0065432190'}], 'destinationAccountInformation': {'bankCode': '035', 'bankName': 'Wema bank', 'accountNumber': '5000373283'}, 'amountPaid': 130, 'totalPayable': 130, 'cardDetails': {}, 'paymentMethod': 'ACCOUNT_TRANSFER', 'currency': 'NGN', 'settlementAmount': '120.00', 'paymentStatus': 'PAID', 'customer': {'name': 'Jauro Data Customer', 'email': 'datacustomer@jauro.com'}}, 'eventType': 'SUCCESSFUL_TRANSACTION'}

print(data['eventData']['transactionReference'])
print(data['eventData']['paymentStatus'])


print("11ff9f4c-4aaf-11ee-be56-0242ac120002".replace('-', ''))

