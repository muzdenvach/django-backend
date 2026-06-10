from django.contrib import admin
from .models import Profile
from django.contrib.auth.models import User

# class ProfileInline(admin.StackedInline):
#     model = Profile



@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    # inlines = [
    #     ProfileInline,
    # ]
    fieldsets = [
        (None, {
           "fields": (
               "fullName", "email", "phone", "src", "alt"
           ),
        }),


    ]
