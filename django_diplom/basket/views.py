from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Basket, BasketItem
from .serializers import BasketSerializer
from products.models import Product


class BasketAPIView(APIView):

    serializer_class = BasketSerializer
    permission_classes = [IsAuthenticated]

    def get_serializer(self, *args, **kwargs):
        return self.serializer_class(*args, **kwargs)

    def get(self, request):
        basket, created = Basket.objects.get_or_create(user=request.user)
        serializer = self.get_serializer(basket)
        return Response(serializer.data["items"])


    def delete(self, request, *args, **kwargs):
        basket = Basket.objects.get(user=self.request.user)
        product_id = request.data.get('id')
        data_count = request.data.get('count')
        basket_item = BasketItem.objects.get(basket=basket, product_id=product_id)
        if data_count >= basket_item.quantity:
            basket_item.delete()
        else:
            basket_item.quantity -= data_count
            basket_item.save()
        return Response(self.get_serializer(basket).data["items"])



    def post(self, request, *args, **kwargs):
        data_dict = request.data
        product_id = data_dict.get('id')
        quantity_to_add = data_dict.get('count', 1)
        basket, created = Basket.objects.get_or_create(user=self.request.user)
        try:
            basket_item = BasketItem.objects.get(basket=basket, product_id=product_id)
            basket_item.quantity += quantity_to_add
            basket_item.save()
        except BasketItem.DoesNotExist:
            product = Product.objects.get(id=product_id)
            basket_item = BasketItem(
                basket=basket,
                product=product,
                quantity=quantity_to_add
            )
            basket_item.save()
        return Response(self.get_serializer(basket).data["items"])

