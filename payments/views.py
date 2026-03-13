
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Merchant, CustomerPayment, VendorPayout
from .serializers import MerchantSerializer, PaymentSerializer, PayoutSerializer

class MerchantViewSet(viewsets.ModelViewSet):
    queryset = Merchant.objects.all()
    serializer_class = MerchantSerializer

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = CustomerPayment.objects.all()
    serializer_class = PaymentSerializer

class PayoutViewSet(viewsets.ModelViewSet):
    queryset = VendorPayout.objects.all()
    serializer_class = PayoutSerializer

@api_view(['GET'])
def merchant_balance(request, merchant_id):
    payments = CustomerPayment.objects.filter(merchant_id=merchant_id)
    payouts = VendorPayout.objects.filter(merchant_id=merchant_id)

    total_payments = sum(p.amount for p in payments)
    total_payouts = sum(p.amount for p in payouts)

    balance = total_payments - total_payouts

    return Response({
        "merchant_id": merchant_id,
        "total_payments": total_payments,
        "total_payouts": total_payouts,
        "balance": balance
    })
