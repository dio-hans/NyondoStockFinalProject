from django.contrib import admin

# code goes here
from .models import (
    Supplier,
    PurchaseOrder,
    PurchaseOrderItem,
    SupplierPayment
)

admin.site.register(Supplier)
admin.site.register(PurchaseOrder)
admin.site.register(PurchaseOrderItem)
admin.site.register(SupplierPayment)

