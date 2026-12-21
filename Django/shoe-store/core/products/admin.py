from django.contrib import admin
from .models import Category, Shoe, ShoeVariant

admin.site.register(Category)
admin.site.register(Shoe)
admin.site.register(ShoeVariant)
