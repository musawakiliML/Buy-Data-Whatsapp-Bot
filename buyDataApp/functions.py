from django.conf import settings
import requests

# settings.configure()


def sendWhatsAppMessage(phone_number, message):
    headers = {"Authorization": settings.WHATSAPP_TOKEN}
    payload = {
        "messaging_product": "whatsapp",
        "reciepient_type": "individual",
        "to": phone_number,
        "type": "text",
        "text": {
            "body": message
        }
    }
    response = requests.post(settings.WHATSAPP_URL,
                             headers=headers, json=payload)
    ans = response.json()
    return ans


# phone_number = "2348102778677"
# message = "hello this is a test message!!!"

# sendWhatsAppMessage(phone_number, message)

# Token - jauro
