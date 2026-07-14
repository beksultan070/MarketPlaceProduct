from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Category, Product, ProductImage
from .serializer import (CategorySerializer,ProductSerializer,ProductImageSerializer)
from .filters import ProductFilter
from .pagination import ProductPagination
from rest_framework.filters import SearchFilter, OrderingFilter


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter,OrderingFilter,]
    filterset_class = ProductFilter
    pagination_class = ProductPagination
    search_fields = ['product_name']
    ordering_fields = ['price', 'created_date']

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user.id)


class ProductImageViewSet(viewsets.ModelViewSet):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer