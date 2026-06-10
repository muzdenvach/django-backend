from django.contrib import admin
from .models import (Tag, Categorie, Product, Specification, ProductImage,
                     Subcategorie, Review, Sale)


admin.site.register(Tag)
admin.site.register(Review)
admin.site.register(Specification)
admin.site.register(Categorie)



class ProductImageInline(admin.StackedInline):
    model = ProductImage


class SaleInline(admin.StackedInline):
    model = Sale

class ReviewsInline(admin.StackedInline):
    model = Review

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    inlines = [
        ProductImageInline, SaleInline, ReviewsInline,
    ]
    fieldsets = [
        (None, {
           "fields": (
               "title", "description", "fullDescription", "specifications",
               "tags",  "category", 'salePrice',
               "price", "count",  "freeDelivery", "limited",
           ),
        }),


    ]



@admin.register(Subcategorie)
class SubcategoriesAdmin(admin.ModelAdmin):

    fieldsets = [
        (None, {
           "fields": (
              "title", "src", "alt", "category"
           ),
        }),


    ]

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):

    fieldsets = [
        (None, {
           "fields": (
               "title", "discount", "product", "date_from", "date_to",
           ),
        }),


    ]
