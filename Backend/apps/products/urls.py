from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoriaViewSet, ProductoViewSet, ProveedorViewSet, CompraViewSet

router = DefaultRouter()
router.register(r'categorias',  CategoriaViewSet,  basename='categoria')
router.register(r'proveedores', ProveedorViewSet,  basename='proveedor')
router.register(r'compras',     CompraViewSet,     basename='compra')
router.register(r'',            ProductoViewSet,   basename='producto')

urlpatterns = [
    path('', include(router.urls)),
]
