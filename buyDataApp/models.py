from django.db import models

# Create your models here.

class UserSessionData(models.Model):
    session_id = models.CharField(max_length=20, blank=True)
    username = models.CharField(max_length=30, blank=True)
    entry_message = models.CharField(max_length=10, blank=True)
    user_input_1 = models.CharField(max_length=10, blank=True)
    user_input_2 = models.CharField(max_length=10, blank=True)
    user_input_3 = models.CharField(max_length=10, blank=True)
    user_input_4 = models.CharField(max_length=10, blank=True)
    user_input_5 = models.CharField(max_length=10, blank=True)
    user_input_6 = models.CharField(max_length=10, blank=True)
    user_input_number = models.CharField(max_length=10, blank=True)
    last_input = models.CharField(max_length=10, blank=True)
    last_menu = models.CharField(max_length=200, blank=True)
    amount = models.CharField(max_length=10, blank=True)
    networks = models.CharField(max_length=10, blank=True)
    order_id = models.CharField(max_length=50, blank=True)
    payment_mode = models.CharField(max_length=50, blank=True)
    
    
    def __str__(self):
        return self.session_id