from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.conf import settings
from uuid import uuid4
import os

# Create your models here.

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20, blank=True)
    phone_id = models.CharField(max_length=20, blank=True)

    # Utility Variables
    unique_id = models.CharField(null=True, blank=True, unique=True, max_length=100)
    date_created = models.DateTimeField(blank=True, null=True)
    last_updated = models.DateTimeField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if self.date_created is None:
            self.date_created = timezone.localtime(timezone.now())
        if self.unique_id is None:
            self.unique_id = str(uuid4()).split('-')[4]
        
        self.last_updated = timezone.localtime(timezone.now())
        super(UserProfile, self).save(*args, **kwargs)
    
    def __str__(self):
        return self.phone_number


class UserSessionData(models.Model):
    session_id = models.CharField(max_length=20, blank=True)
    username = models.CharField(max_length=30, blank=True)
    phone_number = models.CharField(max_length=20, blank=True)
    entry_message = models.CharField(max_length=10, blank=True)
    user_input_1 = models.CharField(max_length=10, blank=True)
    user_input_2 = models.CharField(max_length=10, blank=True)
    user_input_3 = models.CharField(max_length=10, blank=True)
    user_input_4 = models.CharField(max_length=10, blank=True)
    user_input_5 = models.CharField(max_length=10, blank=True)
    user_input_6 = models.CharField(max_length=10, blank=True)
    user_input_number = models.CharField(max_length=10, blank=True)
    data_id = models.CharField(max_length=10, blank=True)
    # last_menu = models.CharField(max_length=200, blank=True)
    data_bundle = models.CharField(max_length=10, blank=True)
    amount = models.CharField(max_length=10, blank=True)
    networks = models.CharField(max_length=10, blank=True)
    order_id = models.CharField(max_length=50, blank=True)
    payment_mode = models.CharField(max_length=50, blank=True)
    transaction_reference = models.CharField(max_length=50, blank=True)

    user_profile = models.ForeignKey(UserProfile, null=True, on_delete=
    models.CASCADE)

    # Utility Variables
    unique_id = models.CharField(null=True, blank=True, unique=True, max_length=100)
    date_created = models.DateTimeField(blank=True, null=True)
    last_updated = models.DateTimeField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if self.date_created is None:
            self.date_created = timezone.localtime(timezone.now())
        if self.unique_id is None:
            self.unique_id = str(uuid4()).split('-')[4]
        
        self.last_updated = timezone.localtime(timezone.now())
        super(UserSessionData, self).save(*args, **kwargs)

    def __str__(self):
        return self.session_id


class DataBundle(models.Model):
    user_profile = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    service = models.CharField(max_length=10, blank=True)
    # network_type = models.CharField(max_length=10, blank=True)
    network_bundle_type = models.CharField(max_length=10, blank=True)
    bundle_amount = models.CharField(max_length=10, blank=True)
    phone_number = models.CharField(max_length=10, blank=True)
    payment_method = models.CharField(max_length=10, blank=True)
    payment_confirmation = models.CharField(max_length=10, blank=True)
    data_confirmation = models.CharField(max_length=10, blank=True)
    order_id = models.CharField(max_length=10, blank=True)


    # Utility Variables
    unique_id = models.CharField(null=True, blank=True, unique=True, max_length=100)
    date_created = models.DateTimeField(blank=True, null=True)
    last_updated = models.DateTimeField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if self.date_created is None:
            self.date_created = timezone.localtime(timezone.now())
        if self.unique_id is None:
            self.unique_id = str(uuid4()).split('-')[4]
        
        self.last_updated = timezone.localtime(timezone.now())
        super(DataBundle, self).save(*args, **kwargs)
    
    def __str__(self):
        return self.phone_number