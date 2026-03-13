
from django.contrib import admin
from .models import Merchant, CustomerPayment, VendorPayout

admin.site.register(Merchant)
admin.site.register(CustomerPayment)
admin.site.register(VendorPayout)
