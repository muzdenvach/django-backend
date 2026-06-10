from rest_framework.serializers import ModelSerializer, SerializerMethodField
from products.models import Product, Tag, Review, ProductImage



class TagSerializer(ModelSerializer):
    class Meta:
        model = Tag
        fields = "__all__"

class ReviewsSerializer(ModelSerializer):
    class Meta:
        model = Review
        fields = "__all__"


class ProductSerializer(ModelSerializer):
    tags = SerializerMethodField()
    images = SerializerMethodField()
    reviews = SerializerMethodField()

    class Meta:
        model = Product
        fields = ("id",  "category" , "price","count", "date",
                  "title", "description","freeDelivery","images" ,"tags" ,
                  "tags", "rating", 'reviews')

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['count'] = self.context['basket_quantity']
        return data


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


class ProductImageSerializer(ModelSerializer):
    class Meta:
        model = ProductImage
        fields = "src", "alt"