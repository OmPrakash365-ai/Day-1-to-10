from django.contrib import admin

# Register your models here.
from .models import LoginUser, signupUser, users, FormModel
admin.site.register(users)
admin.site.register(FormModel)
admin.site.register(LoginUser)
admin.site.register(signupUser)