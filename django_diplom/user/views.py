import os
from rest_framework.permissions import AllowAny

from django.contrib.auth import authenticate, login, logout
import json
from rest_framework import status
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework.views import APIView
from .models import Profile
from .serializers import UserRegistrationSerializer, ProfileSerializer, ProfileUpdateSerializer


from django.contrib.auth.models import User

"""Вход пользователя"""
class LoginAPIView(APIView):
    permission_classes = [AllowAny]
    def post(self, request=Request):
        request_json = list(request.data.keys())[0]
        data_dict = json.loads(request_json)
        username = data_dict['username']
        password = data_dict['password']
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return Response("ok", status=status.HTTP_200_OK)
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

"""Выход пользователя"""
class LogoutAPIView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        logout(request)
        return Response({"detail": "Logout Successful"}, status=status.HTTP_200_OK)

"""Регистрация пользователя"""
class UserRegistrationView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        request_json = list(request.data.keys())[0]
        data_dict = json.loads(request_json)
        serializer = UserRegistrationSerializer(data=data_dict)
        if serializer.is_valid():
            user = User.objects.create_user(username=data_dict['username'], password=data_dict['password'])
            Profile.objects.create(user=user)
            login(request, user)
            return Response("ok", status=status.HTTP_200_OK)

"""Вывод профиля"""
class ProfileAPIView(APIView):

    def get(self, request):
        queryset = Profile.objects.filter(user=request.user)
        serializer = ProfileSerializer(queryset, many=True)
        return Response(serializer.data[0])

    """Обновляем поля пользователя"""
    def post(self, request):
        data_dict = request.data
        serializer = ProfileUpdateSerializer(data=data_dict)
        if serializer.is_valid():

            Profile.objects.filter(user=request.user).update(
                fullName=data_dict['fullName'],
                email=data_dict['email'],
                phone=data_dict['phone']
                )
            response=dict(serializer.data)
            response['avatar'] = data_dict['avatar']
            return Response(response, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

"""Обновление пароля пользователя"""
class PasswordAPIView(APIView):

    def post(self, request):

        user = request.user
        passwords_dict = request.data
        if user.check_password(passwords_dict["currentPassword"]):
            user = User.objects.get(username=request.user)
            user.set_password(passwords_dict["newPassword"])
            user.save()
        return (Response({'message': 'пароль обновлён'}))

"""Обновление аватара"""
class AvatarAPIView(APIView):

    def post(self, request):
        if 'avatar' not in request.FILES:
            return Response({"detail": "файл не найден"}, status=400)

        """Сохраняем новый аватар.
            переменная old_avatar_path хранит путь старой аватарки для удаления"""
        profile, _ = Profile.objects.get_or_create(user=request.user)
        old_avatar_path = os.path.join('media', str(profile.src))
        profile.src = request.FILES["avatar"]
        profile.alt = "аватар пользователя" + request.user.username
        profile.save()

        """Удаляем старый аватар"""
        if os.path.exists(old_avatar_path):
            os.remove(old_avatar_path)
        return Response({'message': 'Аватар обновлён'})