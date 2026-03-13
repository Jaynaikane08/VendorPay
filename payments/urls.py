
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MerchantViewSet, PaymentViewSet, PayoutViewSet, merchant_balance

router = DefaultRouter()
router.register(r'merchants', MerchantViewSet)
router.register(r'payments', PaymentViewSet)
router.register(r'payouts', PayoutViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('balance/<int:merchant_id>/', merchant_balance),
]
