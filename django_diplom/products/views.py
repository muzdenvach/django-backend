import random

from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView, CreateAPIView
from django.shortcuts import get_object_or_404
from rest_framework import status

from rest_framework.pagination import PageNumberPagination

from .serializers import (ProductSerializerList, ProductSerializer, ProductSaleSerializerList, CategorySerializer,
                          TagSerializer, ReviewsSerializer)

from .models import Product, Tag, Categorie, Subcategorie, Review


class CustomPagination(PageNumberPagination):
     page_size = 20
     page_query_param = "currentPage"
     def get_paginated_response(self, data):

         return Response(
             {"items":data,
              'currentPage': self.page.number,
              "lastPage": self.page.paginator.num_pages},

         )

class ProductAPIListView(ListAPIView, PageNumberPagination):
    model = Product.objects
    queryset = model.all()
    serializer_class = ProductSerializerList
    pagination_class = CustomPagination


    def get_queryset(self):


        queryset = self.model.filter(
            price__gte=self.request.query_params.get('filter[minPrice]', 0),
            price__lte=self.request.query_params.get('filter[maxPrice]', 50000000),
        )

        if self.request.query_params.get('filter[name]'):
            queryset = queryset.filter(title__contains=self.request.query_params.get('filter[name]'))
        if self.request.query_params.get('filter[freeDelivery]') == 'true':
            queryset = queryset.filter(freeDelivery=True)
        if self.request.query_params.get('filter[available]') == 'true':
            queryset = queryset.filter(count__gt=0)
        if self.request.query_params.get('tags[]'):
            queryset = queryset.filter(tags=int(self.request.query_params.get('tags[]')))
        if self.request.query_params.get('category'):

            category_filter = self.request.query_params.get('category')

            if Subcategorie.objects.filter(category_id=category_filter).exists():
                category = Subcategorie.objects.filter(category_id=category_filter)
                subcategories_in_category = [item[0] for item in category.values_list('id')]
                queryset = queryset.filter(category__in=subcategories_in_category)
            else:
                queryset = queryset.filter(category=category_filter)

        return queryset


class CategoriesAPIListView(APIView):

    def get(self, request:Request) -> Response:
        categories = Categorie.objects.all()
        serialized = CategorySerializer(categories, many=True)
        return Response (serialized.data)


class TagAPIListView(APIView):

    def get(self, request:Request) -> Response:
        tags = Tag.objects.all()
        serialized = TagSerializer(tags, many=True)
        return Response (serialized.data)

class ProductPopular(APIView):

    def get(self, request: Request) -> Response:
        queryset = Product.objects.filter(rating__gt=0)
        serialized = ProductSerializerList(queryset, many=True)
        return Response(serialized.data)


class ProductLimited(APIView):

    def get(self, request: Request) -> Response:
        queryset = Product.objects.filter(limited=True)
        serialized = ProductSerializerList(queryset, many=True)
        return Response(serialized.data)


class Baner(APIView):

    def get(self, request: Request) -> Response:
        if Product.objects.all():
            products_id = Product.objects.all()
            product_id_list = [item[0] for item in products_id.values_list('id')]
            banner_product = [random.sample(range(0, len(product_id_list) + 1), 2)]
            queryset = Product.objects.filter(id__in=banner_product[0])
            serialized = ProductSerializerList(queryset, many=True)
            return Response(serialized.data)
        return Response()


class Sales(ListAPIView, PageNumberPagination):
    model = Product.objects
    queryset = model.all()
    serializer_class = ProductSaleSerializerList
    pagination_class = CustomPagination

    def get_queryset(self):
        queryset = self.model.filter(salePrice__gt=0)
        return queryset



class ProductAPI(ListAPIView):

    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.filter(pk=self.kwargs.get('pk'))


    def list(self, request, *args, **kwargs):
        response = super(ProductAPI, self).list(request, *args, **kwargs).data[0]

        return Response(response)


class ReviewAPI(CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewsSerializer

    def create(self, request, *args, **kwargs):
        product_id = kwargs.get('pk')
        product = get_object_or_404(Product, id=product_id)
        request_data = request.data.copy()
        request_data['product'] = product_id
        serializer = self.get_serializer(data=request_data)
        if serializer.is_valid():
            serializer.save(product=product)
            product.rating_update()
            return Response(self.queryset.values(), status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
