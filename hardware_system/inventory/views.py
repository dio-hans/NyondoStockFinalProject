from django.shortcuts import render, redirect
from .models import Product, StockMovement
from django.contrib import messages
from django.db.models import F
import datetime
from .models import Category
from django.shortcuts import get_object_or_404
# ... keep your existing imports ...

# Create your views here.

def product_list(request):

    products = Product.objects.all()

    context = {

        'products': products

    }

    return render(
        request,
        'inventory/product_list.html',
        context
    )

def inventory_dashboard(request):
    products = Product.objects.all()

# this one counts the products and stores the number in the variable total_prducts
    total_products = products.count()
    
    # SMART LOW STOCK 
    # Instead of just "10", we compare against the specific reorder_level of each product
    low_stock_products = Product.objects.filter(current_stock__lte=F('reorder_level'))

    # PROFIT POTENTIAL 
    # Show the manager how much profit is sitting on the shelves
    total_stock_value = sum(p.current_stock * p.cost_price for p in products)
    expected_profit = sum(p.current_stock * (p.selling_price - p.cost_price) for p in products)

    recent_movements = StockMovement.objects.order_by('-created_at')[:5]

    context = {
        'total_products': total_products,
        'low_stock_products': low_stock_products,
        'total_stock_value': total_stock_value,
        'expected_profit': expected_profit, # The "Hidden" money in the store
        'recent_movements': recent_movements,
        'products': products[:10] # Show a preview of items
    }
    return render(request, 'inventory/dashboard.html', context)


def product_create(request):

    if request.method == "POST":

        name = request.POST.get('name')

        cat_id = request.POST.get('category')

        cost = float(request.POST.get('cost_price'))

        price = float(request.POST.get('selling_price'))

        uom = request.POST.get('unit_of_measure')

        initial_stock = int(
            request.POST.get('initial_stock', 0)
        )

        # Validation

        if price <= cost:

            messages.error(
                request,
                "Selling price must be greater than cost price."
            )

            return redirect('product_create')

        category = Category.objects.get(id=cat_id)

        sku = (
            f"NYO-"
            f"{category.name[:2].upper()}-"
            f"{name[:3].upper()}-"
            f"{datetime.datetime.now().strftime('%S')}"
        )

        product = Product.objects.create(

            name=name,

            category=category,

            cost_price=cost,

            selling_price=price,

            unit_of_measure=uom,

            sku=sku,

            current_stock=initial_stock

        )

        messages.success(
            request,
            f"{name} added successfully."
        )

        return redirect('product_list')

    categories = Category.objects.all()

    context = {

        'categories': categories

    }

    product = Product.objects.create(...)

    StockMovement.objects.create(

    product=product,

    transaction_type='IN',

    quantity=initial_stock,

    notes='Initial stock registration'

)

    return render(
        request,
        'inventory/product_form.html',
        context
    )



def product_detail(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    stock_movements = StockMovement.objects.filter(
        product=product
    ).order_by('-created_at')

    stock_value = (
        product.current_stock * product.cost_price
    )

    expected_revenue = (
        product.current_stock * product.selling_price
    )

    expected_profit = (
        expected_revenue - stock_value
    )

    is_low_stock = (
        product.current_stock <= product.reorder_level
    )

    context = {

        'product': product,

        'stock_movements': stock_movements,

        'stock_value': stock_value,

        'expected_revenue': expected_revenue,

        'expected_profit': expected_profit,

        'is_low_stock': is_low_stock

    }

    return render(
        request,
        'inventory/product_detail.html',
        context
    )