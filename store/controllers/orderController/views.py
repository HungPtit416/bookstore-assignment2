from django.shortcuts import render, redirect
from store.models.order.models import Cart, CartItem
from store.models.book.models import Book
from store.models.customer.models import Customer
from store.models.order.models import Order, Payment, Shipping

def get_cart(customer):
    """Return active cart for a Customer instance."""
    cart, created = Cart.objects.get_or_create(
        customer=customer,
        is_active=True
    )
    return cart


def add_to_cart(request, book_id):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('/login/?next=' + request.path)
    try:
        customer = Customer.objects.get(id=customer_id)
    except Customer.DoesNotExist:
        request.session.pop('customer_id', None)
        return redirect('/login/?next=' + request.path)

    cart = get_cart(customer)

    book = Book.objects.get(id=book_id)

    item, created = CartItem.objects.get_or_create(
        cart=cart,
        book=book,
        defaults={'quantity': 1}
    )

    if not created:
        item.quantity += 1
        item.save()

    return redirect('/cart/')


def view_cart(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('/login/?next=' + request.path)
    try:
        customer = Customer.objects.get(id=customer_id)
    except Customer.DoesNotExist:
        request.session.pop('customer_id', None)
        return redirect('/login/?next=' + request.path)

    cart = get_cart(customer)

    items = CartItem.objects.filter(cart=cart)

    total = sum(i.book.price * i.quantity for i in items)

    return render(request, 'cart/cart.html', {
        'items': items,
        'total': total
    })

def checkout(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('/login/?next=' + request.path)

    cart = get_cart(customer_id)
    customer = Customer.objects.get(id=customer_id)

    items = CartItem.objects.filter(cart=cart)
    total = sum(i.book.price * i.quantity for i in items)

    payment_options = ['COD', 'Credit Card', 'PayPal']
    shipping_options = [
        {'name': 'Standard', 'fee': 30000},
        {'name': 'Express', 'fee': 60000},
    ]

    if request.method == 'POST':
        method = request.POST.get('payment_method', 'COD')
        ship = request.POST.get('shipping_method', 'Standard')
        ship_fee = next((s['fee'] for s in shipping_options if s['name'] == ship), 30000)

        order = Order.objects.create(
            customer=customer,
            total_price=total + ship_fee,
            status='pending'
        )

        Payment.objects.create(order=order, method_name=method, status='pending')
        Shipping.objects.create(order=order, method_name=ship, fee=ship_fee)

        # Deduct stock quantity for each ordered book
        for item in items:
            book = item.book
            book.stock_quantity -= item.quantity
            book.save()

        cart.is_active = False
        cart.save()

        return render(request, 'cart/success.html', {'order': order})

    return render(request, 'cart/checkout.html', {
        'items': items,
        'total': total,
        'payment_options': payment_options,
        'shipping_options': shipping_options,
    })


def remove_item(request, item_id):
    try:
        item = CartItem.objects.get(id=item_id)
        # Only allow removing from an active cart
        if item.cart.is_active:
            item.delete()
    except CartItem.DoesNotExist:
        pass

    return redirect('/cart/')