from my_monnify import MonnifyCredential, Monnify
import uuid
import json
from uuid import UUID

reserve = Monnify()

api_key = "MK_TEST_AX6V7EJ5U0" #"MK_PROD_YR7JWW84L8"
secret_key = "H53RLD7CHE7LFCQDFSWMXWFRS47RZZD2" #"DVWDCHA5WW8DDEP8T0N28WNPFMK0Q7HF"
contractCode = "3118081843" #'553772272445'
WalletAccountNo = "4848145314" #'8015241068'

merchant_credential = MonnifyCredential(
    api_key, secret_key, contractCode, WalletAccountNo, is_live=False)

token = merchant_credential.get_token()

# paymentReference = uuid.uuid1()
# paymentReference = json.dumps(paymentReference, default=str)

# test_transaction = reserve.one_time_payment(credentials=merchant_credential.credentials(), amount=100.00, customerName="Data Customer", customerEmail="datacustomer@test.com", paymentReference=paymentReference, paymentDescription="Trial Transaction", redirectUrl="", paymentMethods=["ACCOUNT_TRANSFER"])

# if test_transaction['responseMessage'] == "success":
#     transactionReference = test_transaction['responseBody']['transactionReference']
#     print (transactionReference)

# test_bank_transfer = reserve.pay_with_bank_transfer(credentials=merchant_credential.credentials(), transactionReference=transactionReference)
# if test_bank_transfer['responseMessage'] == "success":
#     bank_details = {
#         "Account Number": test_bank_transfer['responseBody']['accountNumber'],
#         "Account Name": test_bank_transfer['responseBody']['accountName'],
#         "Bank Name": test_bank_transfer['responseBody']['bankName'],
#         "Amount": test_bank_transfer['responseBody']['amount']
#     }
#     print(bank_details)

transactionReference='MNFY|91|20230302165841|000027'
test_transaction_status = reserve.get_transaction_status(credentials=merchant_credential.credentials(),transactionReference=transactionReference, token=token)

if test_transaction_status['responseMessage'] == "success":
    if test_transaction_status['responseBody']['paymentStatus'] == 'PAID':
        data = {
            "message":"Payment Successfull"
        }
        print(data)
    elif test_transaction_status['responseBody']['paymentStatus'] == 'PENDING':
        data = {
            "message": "Payment Pending"
        }
        print(data)
    









# bank = reserve.verify_account(
#     credentials = merchant_credential.credentials(),
#     accountNumber='3107022867',
#     bankCode='011'
# )

# print(bank)

# wallet_balance = reserve.get_wallet_balance(credentials=merchant_credential.credentials())

# print(wallet_balance)