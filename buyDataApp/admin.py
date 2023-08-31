from django.contrib import admin
from .models import UserSessionData, UserProfile, DataBundle

# Register your models here.
admin.site.register(UserSessionData)
admin.site.register(UserProfile)
admin.site.register(DataBundle)