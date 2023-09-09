   # Getting Transaction Status
from .models import UserSessionData, DataBundle, UserProfile
from .wallet_funcs import *
from .functions import *
from .data_funcs import *
from .messages import *

def verify_payment_send_data(transaction_reference, transaction_status):

   chat_payment_reference = UserSessionData.objects.get(transaction_reference=transaction_reference)
   print(transaction_status)

   # Creating order id
   order_id = str(uuid.uuid1())
   order_id = order_id.replace('-','')
   chat_payment_reference.order_id = order_id
   chat_payment_reference.save()
   formated_order_id = "*" + order_id + "*"
   payment_message = menu_15(formated_order_id)

   if transaction_status == "PAID":

      sendWhatsAppMessage(chat_payment_reference.phone_number, payment_message)

      data_response = buy_data(
         chat_payment_reference.user_input_2,
         chat_payment_reference.user_input_number,
         chat_payment_reference.data_id)

      # Get User Profile
      user_profile = UserProfile.objects.get(phone_id=chat_payment_reference.session_id)

      # Create Data Bundle
      if data_response == "Failed":
         data_bundle = DataBundle.objects.create(
         user_profile = user_profile,
         service = "Data Bundle",
         network_bundle_type = chat_payment_reference.networks,
         bundle_amount = chat_payment_reference.amount,
         phone_number = chat_payment_reference.user_input_number,
         payment_method = chat_payment_reference.payment_mode,
         payment_confirmation = transaction_status,
         data_confirmation = data_response,
         order_id = chat_payment_reference.order_id
            )
         message = menu_17()
         sendWhatsAppMessage(chat_payment_reference.phone_number, message)

      elif data_response == "Successfull":
         data_bundle = DataBundle.objects.create(
         user_profile = user_profile,
         service = "Data Bundle",
         network_bundle_type = chat_payment_reference.networks,
         bundle_amount = chat_payment_reference.amount,
         phone_number = chat_payment_reference.user_input_number,
         payment_method = chat_payment_reference.payment_mode,
         payment_confirmation = transaction_status,
         data_confirmation = data_response,
         order_id = chat_payment_reference.order_id
            )
         message = verify_send_order(
            chat_payment_reference.user_input_2,
            chat_payment_reference.amount,
            chat_payment_reference.user_input_number)
         sendWhatsAppMessage(chat_payment_reference.phone_number, message)

         message = menu_quit()
         sendWhatsAppMessage(chat_payment_reference.phone_number, message)
      chat_payment_reference.delete()
   elif transaction_status == "FAILED":
      message = failed_order()
      sendWhatsAppMessage(chat_payment_reference.phone_number, message)
     
   return True