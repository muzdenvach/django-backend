from django.contrib.auth.models import User
from django.db import models

from products.models import Product


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.PROTECT)

    created_at = models.DateTimeField(auto_now_add=True)
    full_name = models.TextField()
    email = models.TextField()
    phone = models.TextField()
    delivery_type = models.TextField(null=True, blank=True)
    paymentT_type = models.TextField(null=True, blank=True)
    # total_cost = models.DecimalField(default=0, max_digits=8, decimal_places=2)
    status = models.TextField(null=True, blank=True)
    city = models.TextField(null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    products = models.ManyToManyField(Product, related_name="orders")


    def name_func(self):
        if self.user.profile.fullName:
            return self.user.profile.fullName
        return ""
    def email_func(self):
        if self.user.profile.phone:
            return self.user.profile.phone
        return ""
    def phone_func(self):
        if self.user.profile.email:
            return self.user.profile.email
        return ""

    # def cost(self):
    #     total = Basket.aggregate(total=model.Sum('salePrice'))['total']
    #     return total
    #

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.full_name = self.name_func()
        self.email = self.email_func()
        self.phone = self.phone_func()
