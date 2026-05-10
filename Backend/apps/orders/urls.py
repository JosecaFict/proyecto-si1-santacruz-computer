from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import VentaViewSet, PagoVentaViewSet, DetalleVentaViewSet, FacturaPDFView

router = DefaultRouter()
router.register(r'ventas',   VentaViewSet,       basename='venta')
router.register(r'pagos',    PagoVentaViewSet,   basename='pago')
router.register(r'detalles', DetalleVentaViewSet, basename='detalle-venta')

urlpatterns = [
    path('', include(router.urls)),
    path('ventas/<int:venta_id>/pdf/', FacturaPDFView.as_view(), name='factura-pdf'),
]
