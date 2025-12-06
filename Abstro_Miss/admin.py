from django.contrib import admin
from .models import User , Role , UserProfile

admin.site.register(User)
admin.site.register(Role)
admin.site.register(UserProfile)