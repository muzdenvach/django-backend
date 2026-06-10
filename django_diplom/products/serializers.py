from rest_framework import serializers
from .models import (Product, Tag, ProductImage,
                     Categorie, Subcategorie, Specification, Review, Sale)



class CategorySerializer(serializers.ModelSerializer):
    subcategories = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()

    class Meta:
        model = Categorie
        fields = ("id", "title", 'image', 'subcategories')

    def get_image(self, obj):
        return CategoriesImageSerializer(obj).data

    def get_subcategories(self, obj):
        return SubcategoriesSerializer(obj.subcategorie_set.all(), many=True).data


class SubcategoriesSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    class Meta:
        model = Subcategorie
        fields = ("id", "title", 'image')


    def get_image(self, obj: Categorie):
        return SubcategoriesImageSerializer(obj).data



class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = "__all__"

class ReviewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = "__all__"

class ProductSerializerList(serializers.ModelSerializer):
    tags = serializers.SerializerMethodField()
    images = serializers.SerializerMethodField()
    reviews = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ("id", "category" , "price","count", "date",
                  "title", "description","freeDelivery","images" ,"tags" ,
                  "tags", "rating", 'reviews')
    def get_tags(self, obj):
        return TagSerializer(obj.tags.all(), many=True).data

    def get_images(self, obj):
        return ProductImageSerializer(obj.images.all(), many=True).data

    def get_reviews(self, obj):
        reviews = obj.reviews.all()
        if reviews.exists():
            return len(ReviewsSerializer(reviews, many=True, context=self.context).data)
        else:
            return []


class ProductSerializer(serializers.ModelSerializer):
    tags = serializers.SerializerMethodField()
    images = serializers.SerializerMethodField()
    specifications = serializers.SerializerMethodField()
    date = serializers.DateTimeField()
    price = serializers.FloatField()
    reviews = serializers.SerializerMethodField()


    class Meta:
        model = Product
        fields = "__all__"

    def get_tags(self, obj):
        return TagSerializer(obj.tags.all(), many=True).data

    def get_images(self, obj):
        return ProductImageSerializer(obj.images.all(), many=True).data

    def get_specifications(self, obj):
        return SpecificationsSerializer(obj.specifications.all(), many=True).data

    def get_reviews(self, obj):
        reviews = obj.reviews.all()
        if reviews.exists():
            return ReviewsSerializer(reviews, many=True, context=self.context).data
        else:
            return []


"""Сериализатор скидок"""
class ProductSaleSerializerList(serializers.ModelSerializer):
    dateFrom = serializers.SerializerMethodField()
    dateTo = serializers.SerializerMethodField()
    images = serializers.SerializerMethodField()
    price = serializers.FloatField()

    class Meta:
        model = Product
        fields = ("id",  "price", "salePrice", "count", "title", "images" ,
                   "rating", "dateFrom", "dateTo")

    def get_dateFrom(self, obj):
        return  Sale.objects.filter(product=obj).first().date_from.strftime("%d:%m")
    def get_dateTo(self, obj):
        return Sale.objects.filter(product=obj).first().date_to.strftime("%d:%m")
    def get_images(self, obj):
        return ProductImageSerializer(obj.images.all(), many=True).data


class SpecificationsSerializer(serializers.ModelSerializer):

    class Meta:
        model = Specification
        fields = "__all__"

"""Сериализаторы картинок"""


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = "src", "alt"

class CategoriesImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorie
        fields = "src", "alt"

class SubcategoriesImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subcategorie
        fields = "src", "alt"