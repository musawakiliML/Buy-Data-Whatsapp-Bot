from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('whatsappwebhook', views.whatsAppWebhook, name='whatsapp-webhook'),
    path('monnifywebhook', views.process_webhook, name="monnify-webhook"),
]