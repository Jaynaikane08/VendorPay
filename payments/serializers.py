
from rest_framework import serializers
from .models import Merchant, CustomerPayment, VendorPayout

class MerchantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Merchant
        fields = "__all__"

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerPayment
        fields = "__all__"

class PayoutSerializer(serializers.ModelSerializer):
    class Meta:
        model = VendorPayout
        fields = "__all__"
