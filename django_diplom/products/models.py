
import hashlib
from decimal import Decimal

from django.dispatch.dispatcher import receiver
from django.utils import timezone
from django.db.models.signals import post_delete
from django.core.validators import MaxValueValidator

from django.db import models


def product_images_directory(instance: "ProductImage", filename:str) -> str:
    return "products/product_{pk}/preview/{filename}".format(
        pk=instance.product.pk,
        filename=filename,
    )

class Tag(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name!r}"


class Categorie(models.Model):
    title = models.CharField(max_length=100)
    src = models.ImageField(upload_to=f"categories/", blank= False)
    alt = models.TextField(default="Image alt string")
    def __str__(self):
        return f"{self.title!r}"

class Subcategorie(models.Model):
    # id = models.BigIntegerField(primary_key=True)
    title = models.CharField(max_length=100)
    src = models.ImageField(upload_to=f"subcategories/", blank= False)
    alt = models.TextField(default="Image alt string")
    category =  models.ForeignKey(Categorie, on_delete=models.CASCADE, default=0)

    def generate_id(self):
        subcategory_id = f"{self.category.id}_{self.title}"
        subcategory_hash = (hashlib.sha256(subcategory_id.encode("utf-8"))).digest()[:3]
        return int.from_bytes(subcategory_hash)

    def save(self, *args, **kwargs,):
        self.id=self.generate_id()
        super().save(*args, **kwargs)


    def __str__(self):
        return f"{self.title!r}"

class Specification(models.Model):
    name = models.CharField(max_length=100)
    value = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name}"

class Product(models.Model):

    class Meta:
        ordering = ["title", "price"]


    title = models.CharField(max_length=100)
    description = models.CharField(max_length=100, null=False, blank=True)
    fullDescription = models.TextField(max_length=1000)
    specifications = models.ManyToManyField(Specification)
    tags = models.ManyToManyField(Tag)
    category = models.ForeignKey(Subcategorie, on_delete=models.PROTECT, null=True, blank=True)
    salePrice = models.DecimalField(decimal_places=2, max_digits=8, default=0, null=True, blank=True)
    price = models.DecimalField(default=0, max_digits=8, decimal_places=2)
    count = models.IntegerField(default=0)
    date = models.DateTimeField(auto_now_add=True)
    freeDelivery = models.BooleanField(default=False)
    rating = models.DecimalField(decimal_places=2, max_digits=3, default=0, null=True, blank=True)
    limited = models.BooleanField(default=False)


    @property
    def active_sale(self):
        if not self.pk:
            return None
        """Получить активную акцию для товара"""
        now = timezone.now()
        try:
            sale = Sale.objects.get(
                product=self,
                date_from__lte=now,
                date_to__gte=now
            )
            return sale
        except Sale.DoesNotExist:
            return None

    @property
    def calculated_sale_price(self):
        sale = self.active_sale

        if sale:
            discount_decimal = Decimal(sale.discount) / Decimal(100)
            sale_price = self.price * (Decimal(1) - discount_decimal)
            return sale_price.quantize(Decimal('0.01'))
        return None


    def get_final_price(self):
        sale_price = self.calculated_sale_price
        return sale_price


    def rating_update(self):
        if not self.pk:
            return None
        reviews = Review.objects.filter(product=self)
        reviews_rate_list = list(reviews.values_list('rate', flat=True))
        if reviews_rate_list:
            rating = sum(reviews_rate_list)/len(reviews_rate_list)
            return rating
        return 0

    def save(self, *args, **kwargs):
        sale_price = self.calculated_sale_price
        if sale_price:
            self.salePrice = sale_price
        else:
            self.salePrice = 0
        self.rating= self.rating_update()
        super().save(*args, **kwargs)


    def __str__(self):
        return f"{self.title}"


class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    author = models.CharField(max_length=10)
    email = models.TextField()
    text = models.TextField(null=False, blank=True)
    rate = models.IntegerField(default=0)
    date = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.product.save()
        super().save(*args, **kwargs)



class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images")
    src = models.ImageField(upload_to=product_images_directory, blank= False, null=True)
    alt = models.TextField(default="Image alt string")



class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True, blank=True)
    discount = models.IntegerField(default=0, validators=[MaxValueValidator(100)])
    date_from = models.DateTimeField(default=timezone.now)
    date_to = models.DateTimeField() #Брать дату из формы фронта
    title = models.CharField(max_length=100)


@receiver(post_delete, sender=Review)  # вот этот сигнал
def update_product_rating_on_delete(sender, instance, **kwargs):
    product = instance.product
    product.rating_update()
    product.save(update_fields=['rating'])




