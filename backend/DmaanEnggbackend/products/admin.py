from django.contrib import admin
from .models import Product  # this works only if models.py is in the same app folder

admin.site.register(Product)


