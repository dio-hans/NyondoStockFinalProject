from django.db import models

# models are down below
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
    
class Product(models.Model):

    sku = models.CharField(
        max_length=50,
        unique=True
    )

    name = models.CharField(max_length=100)

    description = models.TextField()

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

    unit_of_measure = models.CharField(
        max_length=50
    )

    cost_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    selling_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return self.name

class Location(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
    
class Inventory(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    location = models.ForeignKey(
        Location,
        on_delete=models.CASCADE
    )

    quantity_on_hand = models.IntegerField(default=0)

    reorder_point = models.IntegerField(default=10)

    reserved_quantity = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.product.name} - {self.location.name}"
    
    
TRANSACTION_TYPES = [
    ('IN', 'Incoming'),
    ('OUT', 'Outgoing'),
    ('ADJ', 'Adjustment'),
]
    
class StockTransaction(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    location = models.ForeignKey(
        Location,
        on_delete=models.CASCADE
    )

    transaction_type = models.CharField(
        max_length=10,
        choices=TRANSACTION_TYPES
    )

    quantity_change = models.IntegerField()

    timestamp = models.DateTimeField(
        auto_now_add=True
    )

    reason_code = models.CharField(
        max_length=255,
        blank=True
    )

    def __str__(self):
        return f"{self.product.name} - {self.transaction_type}"    


