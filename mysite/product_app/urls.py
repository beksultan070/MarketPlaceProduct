from django.urls import path,include
from .views import ProductViewSet,CategoryViewSet,ProductImageViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('categories', CategoryViewSet)
router.register('products', ProductViewSet)
router.register('images', ProductImageViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
