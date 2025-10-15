from django.contrib import admin
from .models import UserRegistration
from .models import SignUpRegistration

# Register your models here.
admin.site.register(UserRegistration)
admin.site.register(SignUpRegistration)
