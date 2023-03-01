from monnify.monnify import MonnifyCredential, Monnify

reserve = Monnify()

api_key = "MK_TEST_AX6V7EJ5U0" #"MK_PROD_YR7JWW84L8"
secret_key = "H53RLD7CHE7LFCQDFSWMXWFRS47RZZD2" #"DVWDCHA5WW8DDEP8T0N28WNPFMK0Q7HF"
contractCode = "3118081843" #'553772272445'
WalletAccountNo = "4848145314" #'8015241068'

merchant_credential = MonnifyCredential(
    api_key, secret_key, contractCode, WalletAccountNo, is_live=False)

# token = merchant_credential.get_token()
# print(token)
# (self.apikey, self.secretKey, self.contract, self.walletId, self.is_live)

# bank = reserve.verify_account(
#     credentials = merchant_credential.credentials(),
#     accountNumber='3107022867',
#     bankCode='011'
# )

# print(bank)

wallet_balance = reserve.get_wallet_balance(credentials=merchant_credential.credentials())

print(wallet_balance)


transfer = reserve.tranfer()