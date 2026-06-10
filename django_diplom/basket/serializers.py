from rest_framework.serializers import ModelSerializer, SerializerMethodField
from .models import Basket, BasketItem
from .product_serializers import ProductSerializer

class BasketSerializer(ModelSerializer):

    items = SerializerMethodField()
    class Meta:
        model = Basket
        fields = "items",

    def get_items(self, obj):
        return ItemsSerializer(obj.items.all(), many=True).data



class ItemsSerializer(ModelSerializer):
    product = SerializerMethodField()
    class Meta:
        model = BasketItem
        fields = "product",

    def get_product(self, obj):
        # Передаем quantity в контекст для ProductSerializer
        return ProductSerializer(
            obj.product,
            context={'basket_quantity': obj.quantity, **self.context}
        ).data
    # def get_product(self, obj):
    #     return ProductSerializer(obj.product).data
    def to_representation(self, instance):
        return self.get_product(instance)


class  QuantitySerializer():
    class Meta:
        model = BasketItem
        fields = "quantity",
