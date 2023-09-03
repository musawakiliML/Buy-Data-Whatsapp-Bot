   # Getting Transaction Status

   while True:
   transaction_status = check_transaction_status(
   transaction_reference)
   print(transaction_status['message'])

   if transaction_status['message'] == "Successfull":
   payment_message = verify_payment(
   chat.session_id)
   order_message = verify_send_order(
   chat.user_input_2, chat.amount, chat.user_input_number)

   if chat.user_input_2 == "1":
   network_id = 4
   elif chat.user_input_2 == "2":
   network_id = 1
   elif chat.user_input_2 == "3":
   network_id = 2
   elif chat.user_input_2 == "4":
   network_id = 3

   sendWhatsAppMessage(
   phonenumber, payment_message)

   # Creating a data bundle
   data_bundle = DataBundle.objects.create(
   user_profile = user_profile,
   service = "Data Bundle",
   network_bundle_type = chat.networks,
   bundle_amount = chat.amount,
   phone_number = chat.user_input_number,
   payment_method = chat.payment_mode,
   payment_confirmation = transaction_status['message']
   )

   # Buying Data

   buy_data_response = buy_data(
   network_id, chat.user_input_number, 6)

   # print(buy_data_response)

   if "error" in buy_data_response.keys():
   data_bundle.data_confirmation = "Error Processing Data Transfer!"
   data_bundle.save()
   message = menu_17()
   sendWhatsAppMessage(
      phonenumber, message)

   user = User.objects.get(username=phoneid)
   user.delete()
   message = menu_quit()
   sendWhatsAppMessage(phonenumber, message)

   elif buy_data_response["Status"] == "successful":
   data_bundle.data_confirmation = "Data Transfer! Successfull"
   data_bundle.save()

   sendWhatsAppMessage(
      phonenumber, order_message)

   user = User.objects.get(username=phoneid)
   user.delete()
   message = menu_quit()
   sendWhatsAppMessage(phonenumber, message)

   elif buy_data_response['Status'] == "failed":
   data_bundle.data_confirmation = "Error Processing Data Transfer!"
   data_bundle.save()
   message = menu_17()
   sendWhatsAppMessage(
      phonenumber, message)

   user = User.objects.get(username=phoneid)
   user.delete()
   message = menu_quit()
   sendWhatsAppMessage(phonenumber, message)