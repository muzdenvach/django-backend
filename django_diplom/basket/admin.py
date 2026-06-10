from django.contrib import admin

from .models import Basket, BasketItem





admin.site.register(BasketItem)


class BasketItemInline(admin.StackedInline):
    model =  BasketItem

@admin.register(Basket)
class BasketAdmin(admin.ModelAdmin):
    inlines = [BasketItemInline]

    fieldsets = [
        (None, {
           "fields": (
               "user", ),
        }),


    ]
