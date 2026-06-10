# from django.contrib.auth.models import User
# from django.db import models as model
#
# from products.models import Product
#
# class Basket(model.Model):
#     user = model.OneToOneField(User, on_delete=model.PROTECT)
#     products = model.ManyToManyField(Product)
#     count = model.PositiveIntegerField(default=0)
#     price = model.DecimalField(decimal_places=2, max_digits=8, default=0, null=True, blank=True)
#
#     def product_count(self):
#         return self.products.count()
#
#     def product_price(self):
#         total = self.products.aggregate(total=model.Sum('salePrice'))['total']
#         return total
#
#
#     def save(self, *args, **kwargs):
#         super().save(*args, **kwargs)
#         self.count = self.product_count()
#         self.price = self.product_price()
#
#     def __str__(self):
#         return f"Basket {self.user}"


from django.contrib.auth.models import User
from django.db import models

from products.models import Product

class Basket(models.Model):
    user = models.OneToOneField(User, on_delete=models.PROTECT, related_name='basket')

class BasketItem(models.Model):
    basket = models.ForeignKey(Basket, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='basket_items')
    quantity = models.PositiveIntegerField(default=1, verbose_name="Количество")
    price_at_time_of_addition = models.DecimalField(max_digits=8, decimal_places=2)

    def save(self, *args, **kwargs):
        self.price_at_time_of_addition = self.product.salePrice * self.quantity
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Корзина: {self.basket.user.username}"