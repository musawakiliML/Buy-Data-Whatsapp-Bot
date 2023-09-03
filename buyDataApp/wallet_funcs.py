from .my_monnify import MonnifyCredential, Monnify
import uuid
import json

reserve = Monnify()

api_key = "MK_TEST_AX6V7EJ5U0" #"MK_PROD_YR7JWW84L8"
secret_key = "H53RLD7CHE7LFCQDFSWMXWFRS47RZZD2" #"DVWDCHA5WW8DDEP8T0N28WNPFMK0Q7HF"
contractCode = "3118081843" #'553772272445'
WalletAccountNo = "4848145314" #'8015241068'

merchant_credential = MonnifyCredential(
    api_key, secret_key, contractCode, WalletAccountNo, is_live=False)

token = merchant_credential.get_token()

def init_transaction(amount: float):
    
    paymentReference = uuid.uuid1()
    paymentReference = json.dumps(paymentReference, default=str)

    transaction = reserve.one_time_payment(credentials=merchant_credential.credentials(), amount=amount, customerName="Jauro Data Customer", customerEmail="datacustomer@jauro.com", paymentReference=paymentReference, paymentDescription="Data Transaction", redirectUrl="", paymentMethods=["ACCOUNT_TRANSFER"])

    if transaction['responseMessage'] == "success":
        transactionReference = transaction['responseBody']['transactionReference']
        #print (transactionReference)
        return transactionReference

def init_bank_transfer(transactionReference: str):
    
    bank_transfer = reserve.pay_with_bank_transfer(credentials=merchant_credential.credentials(), transactionReference=transactionReference)
    if bank_transfer['responseMessage'] == "success":
        bank_details = {
            "Account Number": bank_transfer['responseBody']['accountNumber'],
            "Account Name": bank_transfer['responseBody']['accountName'],
            "Bank Name": bank_transfer['responseBody']['bankName'],
            "Amount": bank_transfer['responseBody']['amount']
        }
        return bank_details

def check_transaction_status(transactionReference: str) -> str:
    
    transaction_status = reserve.get_transaction_status(credentials=merchant_credential.credentials(),transactionReference=transactionReference, token=token)

    if transaction_status['responseMessage'] == "success":
        if transaction_status['responseBody']['paymentStatus'] == 'PAID':
            data = {
                "message":"Successfull"
            }
            return data
            #print(data)
        elif transaction_status['responseBody']['paymentStatus'] == 'PENDING':
            data = {
                "message": "Pending"
            }
            return data
            #print(data)








# bank = reserve.verify_account(
#     credentials = merchant_credential.credentials(),
#     accountNumber='3107022867',
#     bankCode='011'
# )

# print(bank)

# wallet_balance = reserve.get_wallet_balance(credentials=merchant_credential.credentials())

# print(wallet_balance)


# test = init_transaction("100")
# print(test)