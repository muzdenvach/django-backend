from django.contrib.auth.models import User
from django.db import models



def avatar_images_directory(instance: "Profile", filename:str) -> str:
    return "avatars/{user}".format(
        user=instance.user,
        filename=filename,
    )


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    fullName = models.CharField(max_length=25, blank=False, null=False)
    email = models.TextField()
    phone = models.CharField(max_length=25, blank=False, null=False)
    src = models.ImageField(upload_to=avatar_images_directory, blank=False, null=True)
    alt = models.TextField(default="Image alt string")


    def __str__(self):
        return f"{self.user}"
