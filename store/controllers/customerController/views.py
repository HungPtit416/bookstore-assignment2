from django.shortcuts import render, redirect
from store.models.customer.models import Customer


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            customer = Customer.objects.get(email=email)
        except Customer.DoesNotExist:
            return render(request, 'customer/login.html', {'error': 'Email hoặc mật khẩu không đúng'})

        if customer.password == password:
            request.session['customer_id'] = customer.id
            next_url = request.GET.get('next') or '/books/'
            return redirect(next_url)
        else:
            return render(request, 'customer/login.html', {'error': 'Email hoặc mật khẩu không đúng'})

    return render(request, 'customer/login.html')


def logout_view(request):
    request.session.pop('customer_id', None)
    return redirect('/books/')
