from django.contrib import admin

from .models import Order


@admin.register(Order)
class ProductAdmin(admin.ModelAdmin):

    fieldsets = [
        (None, {
           "fields": (
              "user","full_name", "email",
               "phone", "delivery_type", "paymentT_type",
               "status", "city", "address", "products",
           ),
        }),


    ]
