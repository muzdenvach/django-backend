from rest_framework import serializers
from django.contrib.auth.models import User


from .models import Profile



"""Вывод автара"""
class AvatarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = "src", "alt"


"""Вывод профиля пользователя"""
class ProfileSerializer(serializers.ModelSerializer):

    avatar = serializers.SerializerMethodField()
    class Meta:
        model = Profile
        fields = '__all__'

    def get_avatar(self, obj):
        return AvatarSerializer(obj).data

"""Обновление пользователя"""
class ProfileUpdateSerializer(serializers.ModelSerializer):
    fullName = serializers.CharField(max_length=15)
    phone = serializers.CharField(max_length=15)
    email = serializers.EmailField()
    class Meta:
        model = Profile
        fields = "fullName", "email", "phone"

"""Регистрация пользователя"""
class UserRegistrationSerializer(serializers.ModelSerializer):
   class Meta:
        model = User
        fields = ('first_name', 'username', 'password',)

